from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import relationship

from database import Base


class Crop(Base):
    __tablename__ = "crops"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), unique=True, nullable=False, index=True)
    category = Column(String(80), nullable=False)
    optimal_ph_min = Column(Float, nullable=False)
    optimal_ph_max = Column(Float, nullable=False)
    n_req = Column(Float, nullable=False)
    p_req = Column(Float, nullable=False)
    k_req = Column(Float, nullable=False)
    growth_stages = Column(JSON, nullable=False)

    pests = relationship("PestDisease", back_populates="crop", cascade="all, delete-orphan")


class PestDisease(Base):
    __tablename__ = "pests_diseases"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(160), nullable=False, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False, index=True)
    type = Column(String(40), nullable=False)  # fungal, insect, bacterial, viral
    symptoms = Column(Text, nullable=False)
    severity_indicators = Column(Text, nullable=False)

    crop = relationship("Crop", back_populates="pests")
    chemical_advisories = relationship(
        "ChemicalAdvisory", back_populates="pest", cascade="all, delete-orphan"
    )
    organic_alternatives = relationship(
        "OrganicAlternative", back_populates="pest", cascade="all, delete-orphan"
    )


class ChemicalAdvisory(Base):
    __tablename__ = "chemical_advisories"

    id = Column(Integer, primary_key=True, index=True)
    pest_id = Column(Integer, ForeignKey("pests_diseases.id"), nullable=False, index=True)
    chemical_name = Column(String(180), nullable=False)
    cibrc_max_dosage_per_acre = Column(Float, nullable=False)
    unit = Column(String(40), nullable=False)
    waiting_period_days = Column(Integer, nullable=False)
    toxicity_warning = Column(Text, nullable=False)
    estimated_cost_inr = Column(Float, nullable=False)

    pest = relationship("PestDisease", back_populates="chemical_advisories")


class OrganicAlternative(Base):
    __tablename__ = "organic_alternatives"

    id = Column(Integer, primary_key=True, index=True)
    pest_id = Column(Integer, ForeignKey("pests_diseases.id"), nullable=False, index=True)
    remedy_name = Column(String(180), nullable=False)
    category = Column(String(60), nullable=False)  # botanical, bio-fungicide, bio-insecticide
    preparation_guide = Column(Text, nullable=False)
    application_method = Column(Text, nullable=False)
    dosage_per_acre = Column(String(120), nullable=False)
    estimated_cost_inr = Column(Float, nullable=False)
    soil_benefit_score = Column(Integer, nullable=False)  # 1-100 scale

    pest = relationship("PestDisease", back_populates="organic_alternatives")


class AdvisoryLog(Base):
    __tablename__ = "advisory_logs"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True
    )
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False)
    pest_id = Column(Integer, ForeignKey("pests_diseases.id"), nullable=False)
    soil_ph = Column(Float, nullable=False)
    soil_n = Column(Float, nullable=False)
    soil_p = Column(Float, nullable=False)
    soil_k = Column(Float, nullable=False)
    recommended_chemical_id = Column(
        Integer, ForeignKey("chemical_advisories.id"), nullable=True
    )
    recommended_organic_id = Column(
        Integer, ForeignKey("organic_alternatives.id"), nullable=True
    )
    soil_health_status = Column(String(80), nullable=False)

    crop = relationship("Crop")
    pest = relationship("PestDisease")
    chemical = relationship("ChemicalAdvisory")
    organic = relationship("OrganicAlternative")


class KnowledgeGuide(Base):
    __tablename__ = "knowledge_guides"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(180), nullable=False)
    category = Column(String(80), nullable=False, index=True)
    summary = Column(Text, nullable=False)
    steps = Column(JSON, nullable=False)
    target_crops = Column(String(200), nullable=False)
    season_or_frequency = Column(String(120), nullable=False)
    soil_impact = Column(String(160), nullable=False)
