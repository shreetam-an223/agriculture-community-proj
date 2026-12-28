# Pesticide Usage Advisory & Organic Farming Awareness System (AgriShield)

**Context:** Community / Societal Project (`1BCP308`), Dept. of CSE, Bangalore Institute of Technology (BIT), Autonomous under VTU.  
**Team:** Shreetam Anand (`1BI25CS241`), Shreeyansh Vats (`1BI25CS242`), Raunak Mishra (`1BI25CS205`), Saket Kumar (`1BI25CS219`).  
**UN SDGs:** SDG 2 (Zero Hunger), SDG 3 (Good Health), SDG 12 (Responsible Consumption), SDG 15 (Life on Land).

---

## Architecture
- **Backend (`/backend`):** FastAPI, SQLAlchemy ORM, SQLite (`agriculture.db`), deterministic soil & pest advisory engine, and `seed.py` with 10 Indian crops, CIBRC chemical limits, NCONF organic alternatives, and Knowledge Hub guides.
- **Frontend (`/frontend`):** Next.js (App Router, TypeScript), Tailwind CSS, Lucide icons, printable advisory report stylesheet.

---

## Windows PowerShell Setup & Run Commands

### 1. Start the Backend (FastAPI + SQLite)
Open a PowerShell terminal:
```powershell
cd d:\agriculture\backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe seed.py
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
- API Docs (Swagger UI): http://127.0.0.1:8000/docs

### 2. Start the Frontend (Next.js)
Open a second PowerShell terminal:
```powershell
cd d:\agriculture\frontend
npm install
npm run dev
```
- Web App: http://localhost:3000

*(Optional)* To point the frontend to a custom backend URL, create `d:\agriculture\frontend\.env.local` with:
```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```
