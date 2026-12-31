# AgriShield — Pesticide Usage Advisory & Organic Farming Awareness System
**Complete Project Report Reference Document**

- **Course / Code:** Community / Societal Project (`1BCP308`)
- **Institution:** Department of Computer Science & Engineering, Bangalore Institute of Technology (BIT), Autonomous under VTU, K.R. Road, V.V. Pura, Bengaluru – 560004
- **Team Members (4):**
  1. Shreetam Anand (`1BI25CS241`)
  2. Shreeyansh Vats (`1BI25CS242`)
  3. Raunak Mishra (`1BI25CS205`)
  4. Saket Kumar (`1BI25CS219`)
- **Aligned UN Sustainable Development Goals (SDGs):**
  - **SDG 2:** Zero Hunger / Sustainable Agriculture
  - **SDG 3:** Good Health and Well-being
  - **SDG 12:** Responsible Consumption and Production
  - **SDG 15:** Life on Land

---

## 1. Abstract
AgriShield is a full-stack web-based agricultural advisory platform designed to curb the overuse of synthetic chemical pesticides and promote sustainable organic farming. Farmers often apply excessive synthetic pesticides due to lack of dosage awareness, leading to soil degradation, groundwater contamination, and rising input costs. AgriShield accepts Soil Health Card parameters (pH, Nitrogen, Phosphorus, Potassium, Organic Carbon, Electrical Conductivity) and crop-pest observations, evaluates soil balance using a deterministic rule-based expert engine, and outputs **CIBRC-regulated maximum chemical dosage limits** alongside **NCONF-aligned organic bio-pesticide alternatives**, step-by-step preparation guides, per-acre cost savings (₹/acre), Soil Benefit Scores, and a printable/PDF advisory report.

---

## 2. Problem Statement & Objectives
### Problem Statement
1. Indiscriminate spraying of synthetic pesticides above safe limits due to lack of accessible CIBRC dosage and pre-harvest waiting period awareness.
2. Soil fertility decline (pH imbalance, low organic carbon, loss of earthworms and pollinators) and groundwater runoff.
3. High input costs for small and marginal farmers, combined with difficulty interpreting numeric Soil Health Card reports.

### Objectives
- **To accomplish** automated evaluation of Soil Health Card parameters (pH, N, P, K, OC, EC) via interactive inputs or `.txt`/`.csv` report upload.
- **To minimize** toxic chemical runoff by enforcing CIBRC maximum permissible dosage caps and pre-harvest waiting periods.
- **To build** a side-by-side comparison engine highlighting input cost savings (₹/acre) and Soil Benefit Scores (out of 100) for organic alternatives.
- **To implement** a searchable Organic Farming Knowledge Hub and a one-click printable Advisory Report card.

---

## 3. Existing System vs. Proposed System
| Aspect | Existing System | Proposed System (AgriShield) |
|---|---|---|
| **Advisory Source** | Verbal advice from local agri-input dealers or static govt PDFs | Interactive web platform backed by structured CIBRC & NCONF database |
| **Soil Card Usage** | Numeric N-P-K/pH values are hard for farmers to interpret | Instant Low/Optimal/High badges + automated soil conditioning tips |
| **Dosage & Safety** | Frequent overdosing; waiting periods often ignored | Strict CIBRC max dosage/acre, toxicity class, and waiting period warnings |
| **Organic Comparison** | No side-by-side cost or soil-impact comparison | Side-by-side Chemical vs. Organic cards with ₹/acre savings & Soil Benefit Score |
| **Record Keeping** | No audit trail | Automatic logging in SQLite `advisory_logs` + printable PDF report |

---

## 4. Tech Stack & System Architecture
- **Frontend:** Next.js `16.5.3` (App Router, React 19, TypeScript), Tailwind CSS v4, Lucide React (`lucide-react`) icons.
- **Backend:** FastAPI `0.115.6` (Python `3.11.9`), Uvicorn `0.34.0`, SQLAlchemy `2.0.36` ORM, Pydantic `2.10.4`, `python-multipart`.
- **Database:** SQLite (`d:\agriculture\backend\agriculture.db`) — zero-config local persistence, easily portable to PostgreSQL via `DATABASE_URL`.
- **Advisory Engine:** Deterministic rule-based Python expert system (`backend/advisory_engine.py`) — zero AI hallucination risk for regulated chemical dosages.

### Architecture Flow
1. **Presentation Layer (Next.js `/frontend`):** 3 routes (`/`, `/diagnose`, `/knowledge-hub`) communicating via REST JSON APIs.
2. **API Layer (FastAPI `/backend/main.py`):** Validates requests with Pydantic schemas, handles CORS, parses uploaded Soil Health Cards, and invokes the advisory engine.
3. **Rule Engine (`/backend/advisory_engine.py`):** Evaluates soil pH, N, P, K, OC, EC, generates growth-stage guidance, and computes cost & soil comparison.
4. **Data Layer (`/backend/models.py`, `database.py`, `seed.py`):** Persists crops, pests, chemical advisories, organic alternatives, knowledge guides, and diagnostic logs in SQLite.

---

## 5. Complete Project Folder Structure
```text
d:\agriculture\
├── README.md                                  # Windows PowerShell setup & run instructions
├── PROJECT_REPORT_REFERENCE.md                # Full project reference (this document)
├── AgriShield_Project_Report_Reference.pdf    # Exported PDF version of this reference
├── backend\
│   ├── agriculture.db                         # SQLite database file (auto-created & seeded)
│   ├── database.py                            # SQLAlchemy engine & SessionLocal setup
│   ├── models.py                              # 6 ORM tables (Crop, PestDisease, etc.)
│   ├── schemas.py                             # Pydantic request/response models
│   ├── seed.py                                # Seeds 10 crops, 18 pests, 6 guides, 3 sample logs
│   ├── advisory_engine.py                     # Deterministic soil & cost comparison logic
│   ├── main.py                                # FastAPI app, CORS, and 7 REST endpoints
│   ├── requirements.txt                       # Python dependencies
│   └── start.bat                              # Shortcut script to launch FastAPI backend
├── frontend\
│   ├── package.json                           # Next.js, React 19, Tailwind CSS, Lucide icons
│   ├── lib\
│   │   ├── types.ts                           # TypeScript interfaces matching FastAPI schemas
│   │   └── api.ts                             # Fetch client for all backend endpoints
│   ├── components\
│   │   └── Navbar.tsx                         # Responsive navigation bar (hidden in print mode)
│   └── app\
│       ├── globals.css                        # Tailwind v4 theme + @media print rules
│       ├── layout.tsx                         # Root layout with BIT CSE footer
│       ├── page.tsx                           # Dashboard: SDGs, live stats, crops, recent logs
│       ├── diagnose\page.tsx                  # 2-step diagnostic wizard & printable results
│       └── knowledge-hub\page.tsx             # Searchable & filterable organic guides
└── sample_soil_cards\
    ├── tomato_acidic_soil_card.txt            # Sample acidic red loamy soil report
    ├── paddy_balanced_soil_card.txt           # Sample balanced alluvial soil report
    ├── cotton_alkaline_soil_card.txt          # Sample alkaline black cotton soil report
    └── maize_soil_report.csv                  # Sample CSV soil report
```

---

## 6. Database Schema (6 SQLite Tables)
1. **`crops`**: `id`, `name`, `category`, `optimal_ph_min`, `optimal_ph_max`, `n_req`, `p_req`, `k_req`, `growth_stages` (JSON).
2. **`pests_diseases`**: `id`, `name`, `crop_id` (FK → `crops.id`), `type` (`fungal`/`insect`/`bacterial`/`viral`), `symptoms`, `severity_indicators`.
3. **`chemical_advisories`**: `id`, `pest_id` (FK → `pests_diseases.id`), `chemical_name`, `cibrc_max_dosage_per_acre`, `unit`, `waiting_period_days`, `toxicity_warning`, `estimated_cost_inr`.
4. **`organic_alternatives`**: `id`, `pest_id` (FK → `pests_diseases.id`), `remedy_name`, `category` (`botanical`/`bio-fungicide`/`bio-insecticide`), `preparation_guide`, `application_method`, `dosage_per_acre`, `estimated_cost_inr`, `soil_benefit_score`.
5. **`advisory_logs`**: `id`, `created_at`, `crop_id` (FK), `pest_id` (FK), `soil_ph`, `soil_n`, `soil_p`, `soil_k`, `recommended_chemical_id` (FK), `recommended_organic_id` (FK), `soil_health_status`.
6. **`knowledge_guides`**: `id`, `title`, `category`, `summary`, `steps` (JSON), `target_crops`, `season_or_frequency`, `soil_impact`.

---

## 7. Seeded Agricultural Dataset (10 Crops, 18 Pests/Remedies, 6 Guides)
| Crop | Category | Optimal pH | Target NPK (kg/ha) | Seeded Pests & Diseases | Chemical (CIBRC Cap / Cost) | Organic Alternative (Score / Cost) |
|---|---|---|---|---|---|---|
| **Tomato** | Vegetable | 6.0–7.0 | 120-60-80 | Early Blight; Fruit Borer | Mancozeb 75% WP (600 g, ₹680); Emamectin Benzoate 5% SG (80 g, ₹760) | *Trichoderma viride* + Neem Oil (92/100, ₹310); *Bt* + HaNPV (95/100, ₹390) |
| **Paddy (Rice)** | Cereal | 5.5–7.0 | 100-50-50 | Brown Planthopper; Rice Blast | Buprofezin 25% SC (320 ml, ₹840); Tricyclazole 75% WP (120 g, ₹720) | NSKE 5% + Alleyways (90/100, ₹320); *Pseudomonas fluorescens* (94/100, ₹280) |
| **Ragi** | Millet | 5.0–7.5 | 60-40-30 | Finger Millet Blast; Pink Stem Borer | Carbendazim 50% WP (200 g, ₹450); Chlorantraniliprole 18.5% SC (60 ml, ₹690) | *Pseudomonas* + Panchagavya (96/100, ₹240); Neem Cake + *Beauveria* (93/100, ₹350) |
| **Wheat** | Cereal | 6.0–7.5 | 120-60-40 | Yellow Rust; Wheat Aphids | Propiconazole 25% EC (200 ml, ₹620); Imidacloprid 17.8% SL (50 ml, ₹380) | Sour Buttermilk + Cow Urine (91/100, ₹160); *Verticillium* + Neem Oil (92/100, ₹290) |
| **Chilli** | Spice / Veg | 6.0–7.0 | 100-50-50 | Chilli Thrips; Anthracnose | Fipronil 5% SC (400 ml, ₹780); Azoxystrobin 23% SC (200 ml, ₹950) | Dashaparni Ark + Blue Traps (94/100, ₹220); *Trichoderma* + Garlic-Chilli (91/100, ₹310) |
| **Cotton** | Fiber Crop | 6.0–8.0 | 100-50-50 | Pink Bollworm; Whitefly | Profenofos + Cypermethrin (400 ml, ₹720); Diafenthiuron 50% WP (240 g, ₹860) | Neem Oil + *Trichogramma* (93/100, ₹360); *Beauveria* + Yellow Traps (92/100, ₹340) |
| **Maize** | Cereal | 5.5–7.5 | 120-60-40 | Fall Armyworm; Turcicum Blight | Spinetoram 11.7% SC (100 ml, ₹1050); Zineb 75% WP (600 g, ₹540) | *Metarhizium* + Sand-Lime (94/100, ₹330); *Trichoderma* + Jeevamrutha (95/100, ₹250) |
| **Potato** | Tuber / Veg | 5.2–6.5 | 150-80-100 | Late Blight; Tuber Moth | Cymoxanil + Mancozeb (600 g, ₹890); Chlorpyrifos 20% EC (500 ml, ₹520) | *Trichoderma* + *Pseudomonas* (91/100, ₹380); *Bt* + Earthing-Up (94/100, ₹340) |
| **Groundnut** | Oilseed | 6.0–7.0 | 25-50-45 | Tikka Leaf Spot | Hexaconazole 5% EC (400 ml, ₹510) | Neem Oil + Panchagavya + *Trichoderma* (95/100, ₹290) |
| **Sugarcane** | Cash Crop | 6.5–7.5 | 250-100-120 | Early Shoot Borer | Chlorantraniliprole 0.4% GR (4 kg, ₹1150) | *Trichogramma chilonis* + Trash Mulching (97/100, ₹280) |

**Knowledge Hub Guides (6):** NSKE 5% Preparation, Jeevamrutha (Liquid Microbial Soil Enhancer), *Trichoderma viride* Enriched FYM, Panchagavya Bio-Stimulant, Multi-Crop Rotation & Trap Cropping Calendar, Dashaparni Ark (10-Leaf Repellent).

---

## 8. Advisory Engine Rules, Pricing & Scoring Logic
1. **Soil pH Evaluation:** Compares input `ph` against `[optimal_ph_min, optimal_ph_max]`. Flags `Acidic` (recommends agricultural lime/dolomite) or `Alkaline` (recommends gypsum + green manure).
2. **N-P-K Evaluation:** Compares each nutrient against the crop's `n_req`, `p_req`, `k_req`:
   - `< 0.75 × req` → **Low** (recommends Jeevamrutha/Azotobacter for N, Rock Phosphate + PSB for P, KMB/wood ash for K).
   - `0.75 × req` to `1.35 × req` → **Optimal**.
   - `> 1.35 × req` → **High** (warns against lush vegetative growth that attracts pests).
3. **Organic Carbon & EC:** OC `< 0.5%` is flagged Low; EC `> 1.0 dS/m` is flagged Slightly Saline / Saline Stress.
4. **Stage-Specific Guidance:** Flowering/panicle stages warn to protect pollinators; fruiting/maturation stages emphasize the CIBRC waiting period; nursery stages warn against synthetic root toxicity.
5. **Cost & Savings Calculation:**
   - `savings_inr = chemical.estimated_cost_inr - organic.estimated_cost_inr`
   - `savings_percent = (savings_inr / chemical.estimated_cost_inr) × 100`
6. **Soil Benefit Score (90–97 / 100):** Expert-assigned sustainability index stored per organic remedy based on (a) 0-day waiting period & zero residue, (b) non-toxicity to earthworms/pollinators, and (c) active soil-building value (mulch/microbial enrichment).

---

## 9. REST API Endpoints (`FastAPI`)
| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Health check (`{"status": "ok"}`) |
| `GET` | `/api/crops` | List all 10 crops with optimal pH, NPK, and growth stages |
| `GET` | `/api/pests?crop_id={id}` | List pests/diseases for a selected crop |
| `POST` | `/api/advisory/generate` | Evaluate soil + crop + pest, log to `advisory_logs`, return full comparison |
| `GET` | `/api/knowledge-hub` | List/search/filter organic farming guides (`?category=`, `?q=`) |
| `GET` | `/api/advisory/history` | Fetch recent diagnostic logs with calculated ₹/acre savings |
| `POST` | `/api/soil-card/parse` | Regex-extract `pH`, `N`, `P`, `K`, `OC`, `EC` from uploaded `.txt`/`.csv` reports |

---

## 10. Test Cases & Validation
| # | Test Data (Input) | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Tomato, Acidic Soil (`pH 5.3`, `N=68`), Early Blight | Flags Acidic/Low N; caps Mancozeb at `600 g/acre`; recommends *Trichoderma* + Neem Oil (`₹370` saved) | Matches Expected | **Pass** |
| 2 | Paddy, Balanced Soil (`pH 6.4`, `N=105`), Rice Blast | Reports `Optimal Balance`; caps Tricyclazole at `120 g/acre`; recommends *Pseudomonas* (`₹440` saved) | Matches Expected | **Pass** |
| 3 | Upload `cotton_alkaline_soil_card.txt` to `/api/soil-card/parse` | Extracts `pH 8.1`, `N 60`, `P 40`, `K 145`, `OC 0.45`, `EC 1.35` | Extracts all 6 fields | **Pass** |
| 4 | `POST /api/advisory/generate` with invalid `crop_id=999` | Returns HTTP `404` (`Selected crop not found.`) | Returns HTTP `404` | **Pass** |

---

## 11. Data Sources & References
1. **CIBRC (Central Insecticides Board & Registration Committee):** `https://ppqs.gov.in` — Approved pesticide dosages, crop-pest claims, and waiting periods.
2. **Soil Health Card Portal (MoA&FW):** `https://soilhealth.dac.gov.in` — Soil pH, N-P-K, OC, and EC rating standards.
3. **NCONF / ICAR / NIPHM:** `https://ncof.dacnet.nic.in` — Organic bio-pesticide and botanical preparation guides.
4. **Market Cost Estimates:** Representative Indian retail pesticide vs. bio-input costs (₹/acre) for comparative analysis.

---

## 12. Windows PowerShell Run Commands
```powershell
# Terminal 1 — Backend (FastAPI + SQLite)
cd d:\agriculture\backend
.\start.bat
# (Or: .\.venv\Scripts\uvicorn main:app --reload)

# Terminal 2 — Frontend (Next.js)
cd d:\agriculture\frontend
npm run dev
```
- **Web App:** `http://localhost:3000`
- **API Docs (Swagger):** `http://127.0.0.1:8000/docs`
