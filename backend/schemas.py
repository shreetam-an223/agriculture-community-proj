from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class CropOut(BaseModel):
    id: int
    name: str
    category: str
    optimal_ph_min: float
    optimal_ph_max: float
    n_req: float
    p_req: float
    k_req: float
    growth_stages: List[str]

    model_config = {"from_attributes": True}


class PestOut(BaseModel):
    id: int
    name: str
    crop_id: int
    type: str
    symptoms: str
    severity_indicators: str

    model_config = {"from_attributes": True}


class ChemicalAdvisoryOut(BaseModel):
    id: int
    pest_id: int
    chemical_name: str
    cibrc_max_dosage_per_acre: float
    unit: str
    waiting_period_days: int
    toxicity_warning: str
    estimated_cost_inr: float

    model_config = {"from_attributes": True}


class OrganicAlternativeOut(BaseModel):
    id: int
    pest_id: int
    remedy_name: str
    category: str
    preparation_guide: str
    application_method: str
    dosage_per_acre: str
    estimated_cost_inr: float
    soil_benefit_score: int

    model_config = {"from_attributes": True}


class AdvisoryGenerateRequest(BaseModel):
    ph: float = Field(..., ge=0.0, le=14.0)
    n: float = Field(..., ge=0.0, le=1000.0, description="Available Nitrogen in kg/ha")
    p: float = Field(..., ge=0.0, le=500.0, description="Available Phosphorus in kg/ha")
    k: float = Field(..., ge=0.0, le=1000.0, description="Available Potassium in kg/ha")
    organic_carbon: Optional[float] = Field(
        default=0.5, ge=0.0, le=5.0, description="Organic Carbon in %"
    )
    electrical_conductivity: Optional[float] = Field(
        default=0.4, ge=0.0, le=10.0, description="EC in dS/m"
    )
    crop_id: int
    pest_id: int
    growth_stage: str


class NutrientAssessment(BaseModel):
    nutrient: str
    value: float
    unit: str
    target: str
    status: str  # Low, Optimal, High
    recommendation: str


class SoilAnalysis(BaseModel):
    overall_status: str
    ph_status: str  # Acidic, Neutral/Optimal, Alkaline
    ph_note: str
    organic_carbon_status: str
    ec_status: str
    nutrients: List[NutrientAssessment]
    soil_recommendations: List[str]


class CostSoilComparison(BaseModel):
    chemical_cost_inr: float
    organic_cost_inr: float
    savings_inr: float
    savings_percent: float
    soil_benefit_score: int
    chemical_runoff_risk: str
    long_term_verdict: str


class AdvisoryGenerateResponse(BaseModel):
    log_id: int
    created_at: datetime
    crop: CropOut
    pest: PestOut
    growth_stage: str
    soil_analysis: SoilAnalysis
    chemical_advisory: ChemicalAdvisoryOut
    organic_alternative: OrganicAlternativeOut
    stage_guidance: str
    comparison: CostSoilComparison


class AdvisoryLogOut(BaseModel):
    id: int
    created_at: datetime
    crop_name: str
    pest_name: str
    soil_ph: float
    soil_n: float
    soil_p: float
    soil_k: float
    soil_health_status: str
    chemical_name: Optional[str] = None
    organic_remedy_name: Optional[str] = None
    savings_inr: Optional[float] = None


class KnowledgeGuideOut(BaseModel):
    id: int
    title: str
    category: str
    summary: str
    steps: List[str]
    target_crops: str
    season_or_frequency: str
    soil_impact: str

    model_config = {"from_attributes": True}


class SoilCardParseResponse(BaseModel):
    extracted: dict
    raw_text_preview: str
    note: str
