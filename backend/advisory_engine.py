from typing import List

from models import ChemicalAdvisory, Crop, OrganicAlternative, PestDisease
from schemas import (
    CostSoilComparison,
    NutrientAssessment,
    SoilAnalysis,
)


def _assess_nutrient(
    name: str,
    value: float,
    req: float,
    low_tip: str,
    high_tip: str,
) -> NutrientAssessment:
    if value < req * 0.75:
        status = "Low"
        recommendation = low_tip
    elif value > req * 1.35:
        status = "High"
        recommendation = high_tip
    else:
        status = "Optimal"
        recommendation = f"{name} is well balanced for this crop's requirement."

    return NutrientAssessment(
        nutrient=name,
        value=round(value, 1),
        unit="kg/ha",
        target=f"{round(req * 0.75)}–{round(req * 1.35)} kg/ha",
        status=status,
        recommendation=recommendation,
    )


def evaluate_soil(
    crop: Crop,
    ph: float,
    n: float,
    p: float,
    k: float,
    organic_carbon: float,
    electrical_conductivity: float,
) -> SoilAnalysis:
    recommendations: List[str] = []

    if ph < crop.optimal_ph_min:
        ph_status = "Acidic"
        ph_note = (
            f"Soil pH ({ph:.1f}) is below {crop.name}'s optimal range "
            f"({crop.optimal_ph_min:.1f}–{crop.optimal_ph_max:.1f})."
        )
        recommendations.append(
            "Apply agricultural lime or dolomite (200–300 kg/acre) and well-rotted FYM to buffer soil acidity."
        )
    elif ph > crop.optimal_ph_max:
        ph_status = "Alkaline"
        ph_note = (
            f"Soil pH ({ph:.1f}) exceeds {crop.name}'s optimal range "
            f"({crop.optimal_ph_min:.1f}–{crop.optimal_ph_max:.1f})."
        )
        recommendations.append(
            "Incorporate gypsum along with green manure or compost to lower alkalinity and unlock micronutrients."
        )
    else:
        ph_status = "Optimal"
        ph_note = (
            f"Soil pH ({ph:.1f}) is within {crop.name}'s ideal range "
            f"({crop.optimal_ph_min:.1f}–{crop.optimal_ph_max:.1f})."
        )

    nutrients = [
        _assess_nutrient(
            "Nitrogen (N)",
            n,
            crop.n_req,
            "Supplement with Jeevamrutha, vermicompost, or Azotobacter bio-fertilizer.",
            "Avoid excess urea; excessive lush foliage attracts sucking pests and fungal blights.",
        ),
        _assess_nutrient(
            "Phosphorus (P)",
            p,
            crop.p_req,
            "Apply rock phosphate enriched with Phosphate Solubilizing Bacteria (PSB).",
            "High P can lock out Zinc and Iron; pause phosphatic fertilizers this cycle.",
        ),
        _assess_nutrient(
            "Potassium (K)",
            k,
            crop.k_req,
            "Apply Potash Mobilizing Bacteria (KMB), wood ash, or banana-peel compost to boost pest resistance.",
            "Potassium levels are abundant; no extra potash input needed.",
        ),
    ]

    if organic_carbon < 0.5:
        oc_status = "Low (<0.5%)"
        recommendations.append(
            "Organic Carbon is low: apply 2–3 tonnes/acre of FYM or mulched crop residue to rebuild soil biology."
        )
    elif organic_carbon <= 0.75:
        oc_status = "Medium (0.5–0.75%)"
    else:
        oc_status = "High (>0.75%)"

    if electrical_conductivity <= 1.0:
        ec_status = "Normal (Non-Saline)"
    elif electrical_conductivity <= 2.0:
        ec_status = "Slightly Saline"
        recommendations.append(
            "Mild salinity detected: avoid synthetic salt-based fertilizers and irrigate with organic mulch cover."
        )
    else:
        ec_status = "Saline Stress (>2.0 dS/m)"
        recommendations.append(
            "High EC salinity: leach root zone with clean irrigation and incorporate organic compost/gypsum."
        )

    low_count = sum(1 for item in nutrients if item.status == "Low")
    issues: List[str] = []
    if ph_status != "Optimal":
        issues.append(ph_status)
    if low_count > 0:
        issues.append("Nutrient Deficient")
    if organic_carbon < 0.5:
        issues.append("Low Organic Carbon")

    overall_status = "Optimal Balance" if not issues else " / ".join(issues)
    if not recommendations:
        recommendations.append(
            "Maintain current soil vitality with periodic Jeevamrutha drenching and crop residue mulching."
        )

    return SoilAnalysis(
        overall_status=overall_status,
        ph_status=ph_status,
        ph_note=ph_note,
        organic_carbon_status=oc_status,
        ec_status=ec_status,
        nutrients=nutrients,
        soil_recommendations=recommendations,
    )


def build_stage_guidance(growth_stage: str, pest: PestDisease, chemical: ChemicalAdvisory) -> str:
    stage_lower = growth_stage.lower()
    if "flower" in stage_lower or "panicle" in stage_lower or "tassel" in stage_lower:
        return (
            f"At the {growth_stage} stage, pollinator activity is critical. Prefer the organic bio-remedy "
            f"during late evening to protect bees; avoid broad-spectrum chemical sprays."
        )
    if "fruit" in stage_lower or "grain" in stage_lower or "pod" in stage_lower or "matur" in stage_lower or "bulk" in stage_lower:
        return (
            f"At the {growth_stage} stage, strictly observe the {chemical.waiting_period_days}-day "
            f"pre-harvest waiting period if using {chemical.chemical_name}, or choose the zero-residue organic remedy."
        )
    if "nursery" in stage_lower or "seedling" in stage_lower or "germination" in stage_lower:
        return (
            f"At the {growth_stage} stage, young roots are sensitive to synthetic toxicity. "
            f"Bio-priming and botanical sprays effectively suppress {pest.type} pressure without stunting."
        )
    return (
        f"During {growth_stage}, scout 10–15 plants across the field before spraying. "
        f"Initiate the organic alternative at first sign of {pest.name} to prevent chemical lock-in."
    )


def build_comparison(
    chemical: ChemicalAdvisory,
    organic: OrganicAlternative,
) -> CostSoilComparison:
    chem_cost = float(chemical.estimated_cost_inr)
    org_cost = float(organic.estimated_cost_inr)
    savings = round(chem_cost - org_cost, 2)
    savings_pct = round((savings / chem_cost) * 100, 1) if chem_cost > 0 else 0.0

    if chemical.waiting_period_days >= 20 or "Class II" in chemical.toxicity_warning:
        runoff_risk = "High (Groundwater & Beneficial Fauna Risk)"
    else:
        runoff_risk = "Moderate (Requires Strict Dosage Cap)"

    verdict = (
        f"Switching to {organic.remedy_name} saves ₹{max(savings, 0):.0f}/acre ({max(savings_pct, 0):.0f}% lower input cost) "
        f"while achieving a {organic.soil_benefit_score}/100 Soil Health Preservation Score with zero chemical waiting period."
    )

    return CostSoilComparison(
        chemical_cost_inr=chem_cost,
        organic_cost_inr=org_cost,
        savings_inr=savings,
        savings_percent=savings_pct,
        soil_benefit_score=organic.soil_benefit_score,
        chemical_runoff_risk=runoff_risk,
        long_term_verdict=verdict,
    )
