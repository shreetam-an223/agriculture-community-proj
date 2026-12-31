# AgriShield — Complete Technical & Project Context Document
**Pesticide Usage Advisory and Organic Farming Awareness System**  
*BIT Dept. of CSE • Community / Societal Project (`1BCP308`) • Autonomous under VTU*

---

## 1. Project Identity & Team
- **Project Name:** AgriShield (Pesticide Usage Advisory and Organic Farming Awareness System)
- **Institution:** Bangalore Institute of Technology (BIT), K.R. Road, V.V. Pura, Bengaluru – 560004
- **Department:** Computer Science & Engineering (`1BCP308`)
- **Team Members:**
  - Shreetam Anand (`1BI25CS241`)
  - Shreeyansh Vats (`1BI25CS242`)
  - Raunak Mishra (`1BI25CS205`)
  - Saket Kumar (`1BI25CS219`)
- **UN SDGs Aligned:** SDG 2 (Zero Hunger / Sustainable Agriculture), SDG 3 (Good Health), SDG 12 (Responsible Consumption & Production), SDG 15 (Life on Land).

---

## 2. Complete Backend Context (`/backend`)

### 2.1 Database Configuration (`backend/database.py`)
- Uses SQLAlchemy `2.0.36` with SQLite stored at `d:\agriculture\backend\agriculture.db` (`sqlite:///{BASE_DIR / 'agriculture.db'}`).
- `check_same_thread=False` enabled for FastAPI request concurrency.
- `get_db()` dependency yields a `SessionLocal()` and closes it after each request.

### 2.2 ORM Models (`backend/models.py`)
1. **`Crop` (`crops`)**: `id` (PK), `name` (unique, indexed), `category`, `optimal_ph_min`, `optimal_ph_max`, `n_req`, `p_req`, `k_req`, `growth_stages` (JSON array).
2. **`PestDisease` (`pests_diseases`)**: `id` (PK), `name`, `crop_id` (FK `crops.id`), `type` (`fungal`/`insect`/`bacterial`/`viral`), `symptoms`, `severity_indicators`.
3. **`ChemicalAdvisory` (`chemical_advisories`)**: `id` (PK), `pest_id` (FK `pests_diseases.id`), `chemical_name`, `cibrc_max_dosage_per_acre`, `unit`, `waiting_period_days`, `toxicity_warning`, `estimated_cost_inr`.
4. **`OrganicAlternative` (`organic_alternatives`)**: `id` (PK), `pest_id` (FK `pests_diseases.id`), `remedy_name`, `category` (`botanical`/`bio-fungicide`/`bio-insecticide`), `preparation_guide`, `application_method`, `dosage_per_acre`, `estimated_cost_inr`, `soil_benefit_score`.
5. **`AdvisoryLog` (`advisory_logs`)**: `id` (PK), `created_at` (UTC timestamp), `crop_id` (FK), `pest_id` (FK), `soil_ph`, `soil_n`, `soil_p`, `soil_k`, `recommended_chemical_id` (FK), `recommended_organic_id` (FK), `soil_health_status`.
6. **`KnowledgeGuide` (`knowledge_guides`)**: `id` (PK), `title`, `category`, `summary`, `steps` (JSON array), `target_crops`, `season_or_frequency`, `soil_impact`.

### 2.3 Deterministic Advisory Engine (`backend/advisory_engine.py`)
- **`evaluate_soil(crop, ph, n, p, k, organic_carbon, electrical_conductivity)`**:
  - **pH Check:** Compares `ph` against `[crop.optimal_ph_min, crop.optimal_ph_max]`.
    - `< min` → `Acidic` (recommends 200–300 kg/acre agricultural lime or dolomite + well-rotted FYM).
    - `> max` → `Alkaline` (recommends gypsum + green manure/compost).
    - Otherwise → `Optimal`.
  - **N-P-K Assessment (`_assess_nutrient`)**:
    - `< 0.75 * req` → `Low` (N: Jeevamrutha/vermicompost/Azotobacter; P: Rock Phosphate + PSB; K: KMB/wood ash/banana-peel compost).
    - `0.75 * req` to `1.35 * req` → `Optimal`.
    - `> 1.35 * req` → `High` (warns against excess urea causing lush foliage that attracts pests, or P locking out Zinc/Iron).
  - **Organic Carbon (OC):** `< 0.5%` = `Low (<0.5%)` (recommends 2–3 tonnes/acre FYM/mulch); `0.5–0.75%` = `Medium`; `> 0.75%` = `High`.
  - **Electrical Conductivity (EC):** `<= 1.0 dS/m` = `Normal (Non-Saline)`; `1.0–2.0` = `Slightly Saline`; `> 2.0` = `Saline Stress (>2.0 dS/m)`.
  - **Overall Status:** `"Optimal Balance"` if no pH/N-P-K/OC issues; otherwise joins detected issues (e.g., `"Acidic / Nutrient Deficient / Low Organic Carbon"`).
- **`build_stage_guidance(growth_stage, pest, chemical)`**:
  - Flowering / Panicle / Tasseling → Pollinator protection warning; spray organic bio-remedy in late evening.
  - Fruiting / Grain / Pod / Maturation / Bulking → Emphasizes strict `chemical.waiting_period_days` pre-harvest interval or zero-residue organic option.
  - Nursery / Seedling / Germination → Warns of young root sensitivity; recommends bio-priming.
- **`build_comparison(chemical, organic)`**:
  - `savings_inr = round(chem_cost - org_cost, 2)`
  - `savings_percent = round((savings / chem_cost) * 100, 1)`
  - `chemical_runoff_risk`: `"High (Groundwater & Beneficial Fauna Risk)"` if `waiting_period_days >= 20` or `"Class II"` in warning; else `"Moderate (Requires Strict Dosage Cap)"`.

### 2.4 FastAPI Endpoints (`backend/main.py`)
- Startup `lifespan` auto-creates tables and runs `seed_database()` if `crops` table is empty.
- CORS enabled for `http://localhost:3000`, `http://127.0.0.1:3000`, and `*`.
- `GET /api/health` → `{"status": "ok", "service": "agro-advisory-backend"}`
- `GET /api/crops` → All 10 crops sorted alphabetically.
- `GET /api/pests?crop_id={id}` → Pests for selected crop.
- `POST /api/advisory/generate` → Validates `AdvisoryGenerateRequest` (`ph` 0–14, `n` 0–1000, `p` 0–500, `k` 0–1000, `organic_carbon` 0–5, `electrical_conductivity` 0–10, `crop_id`, `pest_id`, `growth_stage`), runs advisory engine, inserts into `advisory_logs`, returns `AdvisoryGenerateResponse`.
- `GET /api/knowledge-hub?category=&q=` → Filters `knowledge_guides` by category and keyword search.
- `GET /api/advisory/history?limit=20` → Returns recent logs joined with crop, pest, chemical, organic remedy, and computed `savings_inr`.
- `POST /api/soil-card/parse` → Accepts `UploadFile`, decodes UTF-8, extracts `ph`, `n`, `p`, `k`, `organic_carbon`, `electrical_conductivity` via case-insensitive regex supporting `:`, `=`, `-`, and `,` delimiters.

---

## 3. Complete Frontend Context (`/frontend`)
- **Framework:** Next.js `16.5.3` (App Router, Turbopack), React 19, TypeScript, Tailwind CSS v4, `lucide-react`.
- **API Client (`frontend/lib/api.ts`):** Uses `NEXT_PUBLIC_API_URL` (defaults to `http://127.0.0.1:8000`) with `cache: "no-store"` so all data is fetched live from SQLite via FastAPI.
- **Pages:**
  1. **`/` (`frontend/app/page.tsx`):** Hero mission banner with UN SDG badges (2, 3, 12, 15), 3 live stat cards (Supported Indian Crops, Organic Bio-Remedy Guides, Avg. Input Cost Savings), Supported Crops & Optimal pH grid, and Recent Diagnostic Logs table.
  2. **`/diagnose` (`frontend/app/diagnose/page.tsx`):**
     - **Step 1:** Soil Health Metrics sliders + numeric inputs (`pH`, `N`, `P`, `K`, `OC`, `EC`) with instant `Low` / `Medium / Optimal` / `High` badges + optional Soil Health Card upload (`.txt`/`.csv`/report) calling `/api/soil-card/parse`.
     - **Step 2:** Crop dropdown (shows optimal pH & target NPK), Growth Stage dropdown, and selectable Pest/Disease cards with symptoms & severity threshold.
     - **Results Dashboard:** Report header with ₹/acre savings badge, Stage-Specific Guidance, Soil Health Verdict card (nutrient breakdown + conditioning recommendations), Side-by-Side Comparison (Amber/Red CIBRC Chemical card vs. Emerald NCONF Organic card), Cost & Long-Term Soil Preservation Verdict banner, and **Print / Download Advisory Report** (`window.print()`).
  3. **`/knowledge-hub` (`frontend/app/knowledge-hub/page.tsx`):** Debounced live search + category filter pills (`All`, `Botanical Extract`, `Bio-Fungicide`, `Soil Regeneration`, `Regenerative Practice`) displaying all 6 guides with numbered preparation steps.
- **Print Styling (`frontend/app/globals.css`):** `@media print` hides `.no-print` elements (Navbar, buttons, footer) and prevents card splits (`.print-break-inside-avoid`).

---

## 4. Complete Knowledge Hub Guides (Seeded in `seed.py`)
1. **Neem Seed Kernel Extract (NSKE 5%) Preparation** (`Botanical Extract`) — 10 kg crushed kernels soaked overnight in 20 L water, filtered, 200 g soap emulsifier, diluted to 200 L/acre.
2. **Jeevamrutha (Liquid Microbial Soil Enhancer)** (`Soil Regeneration`) — 200 L water + 10 kg cow dung + 10 L cow urine + 2 kg jaggery + 2 kg pulse flour + 100 g bund soil, fermented 48–72 hrs.
3. **Trichoderma viride Enriched Farmyard Manure (FYM)** (`Bio-Fungicide`) — 1 kg *Trichoderma viride* mixed in 100 kg moist decomposed FYM, incubated 15 days under moist gunny bags.
4. **Panchagavya (Bio-Stimulant & Immunity Booster)** (`Botanical & Bio-Input`) — 5-product cow-based fermented mix diluted at 3% (300 ml in 10 L water) for foliar spray.
5. **Multi-Crop Rotation & Trap Cropping Calendar** (`Regenerative Practice`) — Legume rotation, 1:14 African Marigold trap rows in Tomato/Chilli, Castor/Maize border crops, Sunhemp/Dhaincha green manure.
6. **Dashaparni Ark (10-Leaf Botanical Broad-Spectrum Repellent)** (`Botanical Extract`) — 2 kg each of 10 local bitter leaves fermented 30 days with cow urine, cow dung, garlic, and chilli; 5–6 L in 200 L water/acre.

---

## 5. Sample Soil Health Cards (`/sample_soil_cards`)
1. `tomato_acidic_soil_card.txt` → `pH 5.3`, `N 68`, `P 32`, `K 54`, `OC 0.38%`, `EC 0.42 dS/m`
2. `paddy_balanced_soil_card.txt` → `pH 6.4`, `N 105`, `P 52`, `K 55`, `OC 0.68%`, `EC 0.55 dS/m`
3. `cotton_alkaline_soil_card.txt` → `pH 8.1`, `N 60`, `P 40`, `K 145`, `OC 0.45%`, `EC 1.35 dS/m`
4. `maize_soil_report.csv` → `pH 6.6`, `N 82`, `P 44`, `K 65`, `OC 0.52%`, `EC 0.48 dS/m`

---

## 6. Viva Q&A Summary
- **Data Sources:** CIBRC (`ppqs.gov.in`) for chemical dosages/waiting periods; Soil Health Card Portal (`soilhealth.dac.gov.in`) for pH/NPK/OC/EC thresholds; NCONF/ICAR (`ncof.dacnet.nic.in`) for organic recipes; representative Indian retail estimates for ₹/acre prices.
- **Soil Benefit Score (90–97/100):** Deterministic expert sustainability index based on 0-day waiting period, pollinator/earthworm safety, and active soil-building value (mulch/microbes).
- **Why Rule-Based Instead of ML?** 100% explainable, deterministic, and zero risk of hallucinating unsafe chemical dosages.
- **How to Run:** Backend `cd backend; .\start.bat` (`http://127.0.0.1:8000`); Frontend `cd frontend; npm run dev` (`http://localhost:3000`).
