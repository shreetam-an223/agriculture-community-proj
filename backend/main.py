import re
from contextlib import asynccontextmanager
from typing import List, Optional

from fastapi import Depends, FastAPI, File, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from advisory_engine import build_comparison, build_stage_guidance, evaluate_soil
from database import Base, SessionLocal, engine, get_db
from models import (
    AdvisoryLog,
    ChemicalAdvisory,
    Crop,
    KnowledgeGuide,
    OrganicAlternative,
    PestDisease,
)
from schemas import (
    AdvisoryGenerateRequest,
    AdvisoryGenerateResponse,
    AdvisoryLogOut,
    CropOut,
    KnowledgeGuideOut,
    PestOut,
    SoilCardParseResponse,
)
from seed import seed_database


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Crop).count() == 0:
            seed_database()
    finally:
        db.close()
    yield


app = FastAPI(
    title="Pesticide Usage Advisory & Organic Farming Awareness API",
    description="CIBRC-aligned chemical dosage limits, NCONF organic alternatives, and soil health diagnostics.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "*",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "agro-advisory-backend"}


@app.get("/api/crops", response_model=List[CropOut])
def list_crops(db: Session = Depends(get_db)):
    return db.query(Crop).order_by(Crop.name.asc()).all()


@app.get("/api/pests", response_model=List[PestOut])
def list_pests(
    crop_id: Optional[int] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(PestDisease)
    if crop_id is not None:
        query = query.filter(PestDisease.crop_id == crop_id)
    return query.order_by(PestDisease.name.asc()).all()


@app.post("/api/advisory/generate", response_model=AdvisoryGenerateResponse)
def generate_advisory(
    payload: AdvisoryGenerateRequest,
    db: Session = Depends(get_db),
):
    crop = db.query(Crop).filter(Crop.id == payload.crop_id).first()
    if not crop:
        raise HTTPException(status_code=404, detail="Selected crop not found.")

    pest = (
        db.query(PestDisease)
        .filter(PestDisease.id == payload.pest_id, PestDisease.crop_id == payload.crop_id)
        .first()
    )
    if not pest:
        raise HTTPException(
            status_code=404,
            detail="Selected pest/disease not found for the chosen crop.",
        )

    chemical = (
        db.query(ChemicalAdvisory).filter(ChemicalAdvisory.pest_id == pest.id).first()
    )
    organic = (
        db.query(OrganicAlternative).filter(OrganicAlternative.pest_id == pest.id).first()
    )
    if not chemical or not organic:
        raise HTTPException(
            status_code=500,
            detail="Advisory records incomplete for this pest in database.",
        )

    soil_analysis = evaluate_soil(
        crop=crop,
        ph=payload.ph,
        n=payload.n,
        p=payload.p,
        k=payload.k,
        organic_carbon=payload.organic_carbon if payload.organic_carbon is not None else 0.5,
        electrical_conductivity=(
            payload.electrical_conductivity
            if payload.electrical_conductivity is not None
            else 0.4
        ),
    )

    stage_guidance = build_stage_guidance(payload.growth_stage, pest, chemical)
    comparison = build_comparison(chemical, organic)

    log = AdvisoryLog(
        crop_id=crop.id,
        pest_id=pest.id,
        soil_ph=payload.ph,
        soil_n=payload.n,
        soil_p=payload.p,
        soil_k=payload.k,
        recommended_chemical_id=chemical.id,
        recommended_organic_id=organic.id,
        soil_health_status=soil_analysis.overall_status,
    )
    db.add(log)
    db.commit()
    db.refresh(log)

    return AdvisoryGenerateResponse(
        log_id=log.id,
        created_at=log.created_at,
        crop=crop,
        pest=pest,
        growth_stage=payload.growth_stage,
        soil_analysis=soil_analysis,
        chemical_advisory=chemical,
        organic_alternative=organic,
        stage_guidance=stage_guidance,
        comparison=comparison,
    )


@app.get("/api/knowledge-hub", response_model=List[KnowledgeGuideOut])
def get_knowledge_hub(
    category: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(KnowledgeGuide)
    if category and category.lower() != "all":
        query = query.filter(KnowledgeGuide.category.ilike(f"%{category}%"))
    guides = query.order_by(KnowledgeGuide.id.asc()).all()
    if q:
        q_lower = q.strip().lower()
        guides = [
            g
            for g in guides
            if q_lower in g.title.lower()
            or q_lower in g.summary.lower()
            or q_lower in g.target_crops.lower()
            or q_lower in g.category.lower()
        ]
    return guides


@app.get("/api/advisory/history", response_model=List[AdvisoryLogOut])
def get_advisory_history(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    logs = (
        db.query(AdvisoryLog)
        .order_by(AdvisoryLog.created_at.desc(), AdvisoryLog.id.desc())
        .limit(limit)
        .all()
    )
    results: List[AdvisoryLogOut] = []
    for log in logs:
        savings = None
        if log.chemical and log.organic:
            savings = round(
                float(log.chemical.estimated_cost_inr) - float(log.organic.estimated_cost_inr),
                2,
            )
        results.append(
            AdvisoryLogOut(
                id=log.id,
                created_at=log.created_at,
                crop_name=log.crop.name if log.crop else "Unknown",
                pest_name=log.pest.name if log.pest else "Unknown",
                soil_ph=log.soil_ph,
                soil_n=log.soil_n,
                soil_p=log.soil_p,
                soil_k=log.soil_k,
                soil_health_status=log.soil_health_status,
                chemical_name=log.chemical.chemical_name if log.chemical else None,
                organic_remedy_name=log.organic.remedy_name if log.organic else None,
                savings_inr=savings,
            )
        )
    return results


@app.post("/api/soil-card/parse", response_model=SoilCardParseResponse)
async def parse_soil_card(file: UploadFile = File(...)):
    raw_bytes = await file.read()
    text = raw_bytes.decode("utf-8", errors="ignore")

    extracted = {}
    patterns = {
        "ph": r"(?:pH|soil\s*ph)\s*[:=\-,]?\s*(\d+(?:\.\d+)?)",
        "n": r"(?:Nitrogen|Avail\.?\s*N|\bN\b)\s*[:=\-,]?\s*(\d+(?:\.\d+)?)",
        "p": r"(?:Phosphorus|Avail\.?\s*P|\bP\b)\s*[:=\-,]?\s*(\d+(?:\.\d+)?)",
        "k": r"(?:Potassium|Avail\.?\s*K|\bK\b)\s*[:=\-,]?\s*(\d+(?:\.\d+)?)",
        "organic_carbon": r"(?:Organic\s*Carbon|\bOC\b)\s*[:=\-,]?\s*(\d+(?:\.\d+)?)",
        "electrical_conductivity": r"(?:Electrical\s*Conductivity|\bEC\b)\s*[:=\-,]?\s*(\d+(?:\.\d+)?)",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            try:
                extracted[key] = float(match.group(1))
            except ValueError:
                pass

    if extracted:
        note = f"Extracted {len(extracted)} soil parameter(s) from {file.filename}."
    else:
        note = (
            f"Uploaded {file.filename}. No plain-text soil values matched (for scanned images/PDFs, "
            "please enter values manually or upload a text/CSV soil report)."
        )

    preview = re.sub(r"\s+", " ", text).strip()[:240]
    return SoilCardParseResponse(
        extracted=extracted,
        raw_text_preview=preview,
        note=note,
    )
