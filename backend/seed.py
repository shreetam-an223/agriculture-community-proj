from database import Base, SessionLocal, engine
from models import (
    AdvisoryLog,
    ChemicalAdvisory,
    Crop,
    KnowledgeGuide,
    OrganicAlternative,
    PestDisease,
)


CROPS_DATA = [
    {
        "name": "Tomato",
        "category": "Vegetable",
        "optimal_ph_min": 6.0,
        "optimal_ph_max": 7.0,
        "n_req": 120.0,
        "p_req": 60.0,
        "k_req": 80.0,
        "growth_stages": ["Nursery / Seedling", "Vegetative", "Flowering", "Fruiting & Ripening"],
        "pests": [
            {
                "name": "Early Blight (Alternaria solani)",
                "type": "fungal",
                "symptoms": "Dark brown concentric rings ('target spots') on older lower leaves, yellowing and premature leaf drop.",
                "severity_indicators": "Rapid upward spread during warm, humid weather; stem lesions and fruit rot near calyx.",
                "chemical": {
                    "chemical_name": "Mancozeb 75% WP",
                    "cibrc_max_dosage_per_acre": 600.0,
                    "unit": "g/acre",
                    "waiting_period_days": 7,
                    "toxicity_warning": "Class III (Slightly Hazardous). Avoid spraying before rain; toxic to aquatic organisms and beneficial soil fungi.",
                    "estimated_cost_inr": 680.0,
                },
                "organic": {
                    "remedy_name": "Trichoderma viride + Neem Oil Foliar Spray",
                    "category": "bio-fungicide",
                    "preparation_guide": "Mix 1 kg Trichoderma viride talc formulation in 20 L water with 100 g jaggery and incubate in shade for 12 hours, then dilute to 200 L. Alternatively, emulsify 600 ml cold-pressed Neem Oil with 200 g khadi soap in 200 L water.",
                    "application_method": "Foliar spray covering both upper and lower leaf surfaces during early morning or late evening.",
                    "dosage_per_acre": "1 kg Trichoderma viride in 200 L water / acre",
                    "estimated_cost_inr": 310.0,
                    "soil_benefit_score": 92,
                },
            },
            {
                "name": "Fruit Borer (Helicoverpa armigera)",
                "type": "insect",
                "symptoms": "Circular boreholes on green and ripening fruits with larval frass; young larvae feed on buds and flowers.",
                "severity_indicators": "More than 1 larva per plant or >5% bored fruits across random field scouting.",
                "chemical": {
                    "chemical_name": "Emamectin Benzoate 5% SG",
                    "cibrc_max_dosage_per_acre": 80.0,
                    "unit": "g/acre",
                    "waiting_period_days": 5,
                    "toxicity_warning": "Class II (Moderately Hazardous). Highly toxic to honeybees and aquatic invertebrates; do not spray during peak pollinator foraging.",
                    "estimated_cost_inr": 760.0,
                },
                "organic": {
                    "remedy_name": "Bacillus thuringiensis (Bt) + HaNPV Bio-Control",
                    "category": "bio-insecticide",
                    "preparation_guide": "Dissolve 400 g Bacillus thuringiensis var. kurstaki WP in 200 L water along with 200 ml jaggery solution as a UV protectant and feeding stimulant.",
                    "application_method": "Spray at dusk targeting flower clusters and young fruits; install 5 pheromone traps/acre.",
                    "dosage_per_acre": "400 g Bt WP in 200 L water / acre",
                    "estimated_cost_inr": 390.0,
                    "soil_benefit_score": 95,
                },
            },
        ],
    },
    {
        "name": "Paddy (Rice)",
        "category": "Cereal",
        "optimal_ph_min": 5.5,
        "optimal_ph_max": 7.0,
        "n_req": 100.0,
        "p_req": 50.0,
        "k_req": 50.0,
        "growth_stages": ["Nursery", "Active Tillering", "Panicle Initiation", "Grain Filling"],
        "pests": [
            {
                "name": "Brown Planthopper (Nilaparvata lugens)",
                "type": "insect",
                "symptoms": "Yellowing of lower leaves followed by sudden drying in circular patches known as 'hopper burn'.",
                "severity_indicators": "10 or more hoppers per hill at tillering or panicle initiation stage.",
                "chemical": {
                    "chemical_name": "Buprofezin 25% SC",
                    "cibrc_max_dosage_per_acre": 320.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 20,
                    "toxicity_warning": "Class III. Excessive pyrethroid or neonicotinoid use triggers hopper resurgence and contaminates paddy standing water.",
                    "estimated_cost_inr": 840.0,
                },
                "organic": {
                    "remedy_name": "Neem Seed Kernel Extract (NSKE 5%) + Alleyways",
                    "category": "botanical",
                    "preparation_guide": "Soak 10 kg crushed neem seed kernels in 20 L water overnight. Filter through muslin cloth, add 200 g soap solution, and dilute to 200 L water.",
                    "application_method": "Drain standing water for 2–3 days and direct spray toward the base of rice tillers.",
                    "dosage_per_acre": "200 L of 5% NSKE spray / acre",
                    "estimated_cost_inr": 320.0,
                    "soil_benefit_score": 90,
                },
            },
            {
                "name": "Rice Blast (Magnaporthe oryzae)",
                "type": "fungal",
                "symptoms": "Spindle-shaped spots with grey-white centers and brown margins on leaves; blackened neck below panicle.",
                "severity_indicators": "Neck blast lesions at booting/heading causing chaffy, unfilled grains.",
                "chemical": {
                    "chemical_name": "Tricyclazole 75% WP",
                    "cibrc_max_dosage_per_acre": 120.0,
                    "unit": "g/acre",
                    "waiting_period_days": 30,
                    "toxicity_warning": "Class II. Persistent residue risk in exported/milled grain; strictly observe 30-day pre-harvest interval.",
                    "estimated_cost_inr": 720.0,
                },
                "organic": {
                    "remedy_name": "Pseudomonas fluorescens Bio-Spray",
                    "category": "bio-fungicide",
                    "preparation_guide": "Mix 1 kg Pseudomonas fluorescens formulation in 200 L clean water. Do not mix with chemical bactericides or copper sprays.",
                    "application_method": "Foliar spray at active tillering and repeat at booting stage in the evening.",
                    "dosage_per_acre": "1 kg in 200 L water / acre",
                    "estimated_cost_inr": 280.0,
                    "soil_benefit_score": 94,
                },
            },
        ],
    },
    {
        "name": "Ragi (Finger Millet)",
        "category": "Millet",
        "optimal_ph_min": 5.0,
        "optimal_ph_max": 7.5,
        "n_req": 60.0,
        "p_req": 40.0,
        "k_req": 30.0,
        "growth_stages": ["Seedling", "Tillering", "Earhead Emergence", "Grain Maturation"],
        "pests": [
            {
                "name": "Finger Millet Blast (Pyricularia grisea)",
                "type": "fungal",
                "symptoms": "Diamond-shaped greyish lesions on leaves and dark brown rotting at neck and finger joints.",
                "severity_indicators": "Neck and finger blast exceeding 5% during cloudy, high-humidity spells.",
                "chemical": {
                    "chemical_name": "Carbendazim 50% WP",
                    "cibrc_max_dosage_per_acre": 200.0,
                    "unit": "g/acre",
                    "waiting_period_days": 21,
                    "toxicity_warning": "Class III (Restricted use advisory). Overuse harms earthworms and beneficial mycorrhizal fungi.",
                    "estimated_cost_inr": 450.0,
                },
                "organic": {
                    "remedy_name": "Pseudomonas fluorescens + Panchagavya",
                    "category": "bio-fungicide",
                    "preparation_guide": "Mix 1 kg Pseudomonas fluorescens and 6 L aged Panchagavya in 200 L water; stir thoroughly and filter before filling sprayer.",
                    "application_method": "Spray at tillering and 50% earhead emergence stages.",
                    "dosage_per_acre": "200 L combined bio-spray / acre",
                    "estimated_cost_inr": 240.0,
                    "soil_benefit_score": 96,
                },
            },
            {
                "name": "Pink Stem Borer (Sesamia inferens)",
                "type": "insect",
                "symptoms": "Central shoot dries up forming 'dead hearts' in young plants and 'white earheads' at flowering.",
                "severity_indicators": "More than 5% dead hearts in early vegetative stage.",
                "chemical": {
                    "chemical_name": "Chlorantraniliprole 18.5% SC",
                    "cibrc_max_dosage_per_acre": 60.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 14,
                    "toxicity_warning": "Class III. Toxic to aquatic invertebrates; avoid runoff into farm ponds.",
                    "estimated_cost_inr": 690.0,
                },
                "organic": {
                    "remedy_name": "Neem Cake Soil Incorporation + Beauveria bassiana",
                    "category": "bio-insecticide",
                    "preparation_guide": "Apply 100 kg powdered Neem Cake to soil during inter-cultivation, and mix 1 kg Beauveria bassiana in 200 L water.",
                    "application_method": "Foliar drench into leaf whorls in late afternoon.",
                    "dosage_per_acre": "1 kg Beauveria + 100 kg Neem Cake / acre",
                    "estimated_cost_inr": 350.0,
                    "soil_benefit_score": 93,
                },
            },
        ],
    },
    {
        "name": "Wheat",
        "category": "Cereal",
        "optimal_ph_min": 6.0,
        "optimal_ph_max": 7.5,
        "n_req": 120.0,
        "p_req": 60.0,
        "k_req": 40.0,
        "growth_stages": ["Crown Root Initiation", "Tillering", "Booting & Heading", "Grain Filling"],
        "pests": [
            {
                "name": "Yellow / Stripe Rust (Puccinia striiformis)",
                "type": "fungal",
                "symptoms": "Bright yellow-orange pustules arranged in linear stripes along leaf blades.",
                "severity_indicators": "Clustered foci spreading rapidly under cool (10–15°C) dewy mornings.",
                "chemical": {
                    "chemical_name": "Propiconazole 25% EC",
                    "cibrc_max_dosage_per_acre": 200.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 30,
                    "toxicity_warning": "Class II. Avoid drift to adjacent vegetable plots; excessive triazole use reduces soil microbial diversity.",
                    "estimated_cost_inr": 620.0,
                },
                "organic": {
                    "remedy_name": "Sour Buttermilk + Fermented Cow Urine Spray",
                    "category": "botanical",
                    "preparation_guide": "Ferment 10 L sour buttermilk (chaach) in an earthen pot for 7 days. Dilute 10 L fermented buttermilk + 5 L cow urine in 185 L water.",
                    "application_method": "Fine mist foliar spray at first appearance of yellow rust pustules; repeat after 10 days.",
                    "dosage_per_acre": "200 L diluted fermented spray / acre",
                    "estimated_cost_inr": 160.0,
                    "soil_benefit_score": 91,
                },
            },
            {
                "name": "Wheat Aphids (Sitobion avenae)",
                "type": "insect",
                "symptoms": "Colonies of green/brown aphids sucking sap on earheads and flag leaves; sticky honeydew & sooty mold.",
                "severity_indicators": "10–15 aphids per earhead during milky grain stage.",
                "chemical": {
                    "chemical_name": "Imidacloprid 17.8% SL",
                    "cibrc_max_dosage_per_acre": 50.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 21,
                    "toxicity_warning": "Class II (Neonicotinoid). Severe risk to honeybees and groundwater leaching.",
                    "estimated_cost_inr": 380.0,
                },
                "organic": {
                    "remedy_name": "Verticillium lecanii + Neem Oil 1500 ppm",
                    "category": "bio-insecticide",
                    "preparation_guide": "Mix 800 g Verticillium lecanii WP with 400 ml Neem Oil (1500 ppm) and 100 ml soap emulsifier in 200 L water.",
                    "application_method": "Spray in the evening when humidity is high for effective fungal colonization on aphids.",
                    "dosage_per_acre": "800 g Verticillium + 400 ml Neem Oil / acre",
                    "estimated_cost_inr": 290.0,
                    "soil_benefit_score": 92,
                },
            },
        ],
    },
    {
        "name": "Chilli",
        "category": "Spice / Vegetable",
        "optimal_ph_min": 6.0,
        "optimal_ph_max": 7.0,
        "n_req": 100.0,
        "p_req": 50.0,
        "k_req": 50.0,
        "growth_stages": ["Nursery", "Vegetative", "Flowering", "Pod Formation"],
        "pests": [
            {
                "name": "Chilli Thrips & Leaf Curl (Scirtothrips dorsalis)",
                "type": "insect",
                "symptoms": "Upward curling and crinkling of young leaves ('murda' disease), silvery streaks on undersides.",
                "severity_indicators": "More than 5 thrips per terminal shoot or >10% curled plants.",
                "chemical": {
                    "chemical_name": "Fipronil 5% SC",
                    "cibrc_max_dosage_per_acre": 400.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 15,
                    "toxicity_warning": "Class II. Highly toxic to bees, birds, and aquatic life; do not exceed 2 sprays per season.",
                    "estimated_cost_inr": 780.0,
                },
                "organic": {
                    "remedy_name": "Dashaparni Ark + Blue Sticky Traps",
                    "category": "botanical",
                    "preparation_guide": "Ferment 10 local bitter leaves (Neem, Custard Apple, Datura, Calotropis, etc.) with cow dung and cow urine for 30 days. Strain and dilute 6 L Dashaparni Ark in 200 L water.",
                    "application_method": "Spray thoroughly on terminal shoots; install 15 blue sticky traps per acre.",
                    "dosage_per_acre": "6 L Dashaparni Ark in 200 L water / acre",
                    "estimated_cost_inr": 220.0,
                    "soil_benefit_score": 94,
                },
            },
            {
                "name": "Anthracnose / Fruit Rot (Colletotrichum capsici)",
                "type": "fungal",
                "symptoms": "Sunken circular necrotic spots on ripe red chillies with concentric rings of black acervuli.",
                "severity_indicators": "High moisture and >5% fruit spotting during pod maturation.",
                "chemical": {
                    "chemical_name": "Azoxystrobin 23% SC",
                    "cibrc_max_dosage_per_acre": 200.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 5,
                    "toxicity_warning": "Class III. Repeated strobilurin sprays rapidly induce fungal resistance.",
                    "estimated_cost_inr": 950.0,
                },
                "organic": {
                    "remedy_name": "Trichoderma harzianum + Garlic-Chilli Extract",
                    "category": "bio-fungicide",
                    "preparation_guide": "Mix 1 kg Trichoderma harzianum in 200 L water; alternately prepare extract by grinding 500 g garlic + 250 g green chilli, soaking overnight, and diluting in 200 L water.",
                    "application_method": "Foliar spray at fruit set and 15 days later.",
                    "dosage_per_acre": "1 kg Trichoderma harzianum / acre",
                    "estimated_cost_inr": 310.0,
                    "soil_benefit_score": 91,
                },
            },
        ],
    },
    {
        "name": "Cotton",
        "category": "Fiber Crop",
        "optimal_ph_min": 6.0,
        "optimal_ph_max": 8.0,
        "n_req": 100.0,
        "p_req": 50.0,
        "k_req": 50.0,
        "growth_stages": ["Seedling", "Square Formation", "Flowering", "Boll Development"],
        "pests": [
            {
                "name": "Pink Bollworm (Pectinophora gossypiella)",
                "type": "insect",
                "symptoms": "Rosette flowers, larvae boring into bolls, stained lint and premature boll opening.",
                "severity_indicators": "8–10 moths per pheromone trap per night for 3 consecutive nights, or >10% rosetted flowers.",
                "chemical": {
                    "chemical_name": "Profenofos 40% + Cypermethrin 4% EC",
                    "cibrc_max_dosage_per_acre": 400.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 15,
                    "toxicity_warning": "Class II (Organophosphate + Pyrethroid). High dermal toxicity to sprayers; wear full PPE and mask.",
                    "estimated_cost_inr": 720.0,
                },
                "organic": {
                    "remedy_name": "Neem Oil 1500 ppm + Trichogramma Egg Cards",
                    "category": "bio-insecticide",
                    "preparation_guide": "Release 20,000 Trichogramma bactrae parasitoid eggs/acre (4 cards). Supplement with 1 L Neem Oil (1500 ppm) + 200 g soap in 200 L water.",
                    "application_method": "Staple Trichogramma cards under leaves at 45–60 DAS; spray Neem Oil 7 days later.",
                    "dosage_per_acre": "4 Tricho-cards + 1 L Neem Oil / acre",
                    "estimated_cost_inr": 360.0,
                    "soil_benefit_score": 93,
                },
            },
            {
                "name": "Cotton Whitefly (Bemisia tabaci)",
                "type": "insect",
                "symptoms": "Yellowing of leaves, sticky honeydew secretion, black sooty mold, and vectoring of Leaf Curl Virus.",
                "severity_indicators": "6–8 whitefly adults per leaf on upper canopy.",
                "chemical": {
                    "chemical_name": "Diafenthiuron 50% WP",
                    "cibrc_max_dosage_per_acre": 240.0,
                    "unit": "g/acre",
                    "waiting_period_days": 21,
                    "toxicity_warning": "Class II. Toxic to fish and silkworms; avoid spray drift near mulberry gardens.",
                    "estimated_cost_inr": 860.0,
                },
                "organic": {
                    "remedy_name": "Beauveria bassiana + Yellow Sticky Traps",
                    "category": "bio-insecticide",
                    "preparation_guide": "Mix 1 kg Beauveria bassiana (1x10^8 CFU/g) with 200 ml vegetable oil sticker in 200 L water.",
                    "application_method": "Install 20 yellow sticky traps/acre and spray Beauveria in the evening.",
                    "dosage_per_acre": "1 kg Beauveria bassiana / acre",
                    "estimated_cost_inr": 340.0,
                    "soil_benefit_score": 92,
                },
            },
        ],
    },
    {
        "name": "Maize",
        "category": "Cereal",
        "optimal_ph_min": 5.5,
        "optimal_ph_max": 7.5,
        "n_req": 120.0,
        "p_req": 60.0,
        "k_req": 40.0,
        "growth_stages": ["Seedling (V2-V4)", "Knee-High (V6-V8)", "Tasseling & Silking", "Grain Filling"],
        "pests": [
            {
                "name": "Fall Armyworm (Spodoptera frugiperda)",
                "type": "insect",
                "symptoms": "Ragged window-pane feeding holes in whorl leaves with abundant sawdust-like frass.",
                "severity_indicators": "More than 10% whorl damage at knee-high stage.",
                "chemical": {
                    "chemical_name": "Spinetoram 11.7% SC",
                    "cibrc_max_dosage_per_acre": 100.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 7,
                    "toxicity_warning": "Class III. Expensive synthetic; overuse leads to rapid resistance in Fall Armyworm.",
                    "estimated_cost_inr": 1050.0,
                },
                "organic": {
                    "remedy_name": "Metarhizium anisopliae + Sand-Lime Whorl Application",
                    "category": "bio-insecticide",
                    "preparation_guide": "Mix 1 kg Metarhizium anisopliae in 200 L water for spraying, OR mix 9 kg fine dry sand with 1 kg slaked lime (or neem cake powder) for whorl placement.",
                    "application_method": "Direct spray into the central leaf whorl during evening hours.",
                    "dosage_per_acre": "1 kg Metarhizium anisopliae in 200 L water / acre",
                    "estimated_cost_inr": 330.0,
                    "soil_benefit_score": 94,
                },
            },
            {
                "name": "Turcicum Leaf Blight (Exserohilum turcicum)",
                "type": "fungal",
                "symptoms": "Long, elliptical, grey-green to tan cigar-shaped lesions (5–15 cm) on lower leaves.",
                "severity_indicators": "Lesions reaching ear leaf before tasseling.",
                "chemical": {
                    "chemical_name": "Zineb 75% WP",
                    "cibrc_max_dosage_per_acre": 600.0,
                    "unit": "g/acre",
                    "waiting_period_days": 15,
                    "toxicity_warning": "Class III. Persistent zinc-dithiocarbamate residue; avoid grazing fodder within 15 days.",
                    "estimated_cost_inr": 540.0,
                },
                "organic": {
                    "remedy_name": "Trichoderma viride + Jeevamrutha Foliar Boost",
                    "category": "bio-fungicide",
                    "preparation_guide": "Filter 10 L mature Jeevamrutha and mix with 1 kg Trichoderma viride in 190 L water.",
                    "application_method": "Foliar spray at knee-high and pre-tasseling stages.",
                    "dosage_per_acre": "200 L bio-fungicide mix / acre",
                    "estimated_cost_inr": 250.0,
                    "soil_benefit_score": 95,
                },
            },
        ],
    },
    {
        "name": "Potato",
        "category": "Tuber / Vegetable",
        "optimal_ph_min": 5.2,
        "optimal_ph_max": 6.5,
        "n_req": 150.0,
        "p_req": 80.0,
        "k_req": 100.0,
        "growth_stages": ["Sprouting", "Vegetative & Stolon", "Tuber Initiation", "Tuber Bulking"],
        "pests": [
            {
                "name": "Late Blight (Phytophthora infestans)",
                "type": "fungal",
                "symptoms": "Water-soaked dark lesions on leaf tips/margins with white cottony growth on undersides in cool fog.",
                "severity_indicators": "Rapid foliage collapse within 48–72 hours under >85% RH and 12–20°C.",
                "chemical": {
                    "chemical_name": "Cymoxanil 8% + Mancozeb 64% WP",
                    "cibrc_max_dosage_per_acre": 600.0,
                    "unit": "g/acre",
                    "waiting_period_days": 14,
                    "toxicity_warning": "Class III. High risk of groundwater contamination in sandy soils if over-applied.",
                    "estimated_cost_inr": 890.0,
                },
                "organic": {
                    "remedy_name": "Trichoderma harzianum + Copper-Free Botanical Shield",
                    "category": "bio-fungicide",
                    "preparation_guide": "Mix 1.5 kg Trichoderma harzianum + 500 g Pseudomonas fluorescens in 200 L water with 200 ml neem-based sticker.",
                    "application_method": "Preventive foliar spray before canopy closure and after foggy nights.",
                    "dosage_per_acre": "2 kg combined bio-agents in 200 L water / acre",
                    "estimated_cost_inr": 380.0,
                    "soil_benefit_score": 91,
                },
            },
            {
                "name": "Potato Tuber Moth (Phthorimaea operculella)",
                "type": "insect",
                "symptoms": "Leaf mining tunnels in foliage and narrow galleries filled with dark frass inside exposed tubers.",
                "severity_indicators": "Exposed tubers near soil cracks or >5% mined foliage.",
                "chemical": {
                    "chemical_name": "Chlorpyrifos 20% EC",
                    "cibrc_max_dosage_per_acre": 500.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 21,
                    "toxicity_warning": "Class II (Organophosphate). High human neurotoxicity and kills beneficial soil beetles and earthworms.",
                    "estimated_cost_inr": 520.0,
                },
                "organic": {
                    "remedy_name": "Bacillus thuringiensis (Bt) + Proper Earthing-Up",
                    "category": "bio-insecticide",
                    "preparation_guide": "Dissolve 500 g Bt WP in 200 L water; combine with mulching and deep earthing-up to cover exposed tubers.",
                    "application_method": "Spray foliage and ridge bases at tuber bulking stage.",
                    "dosage_per_acre": "500 g Bt WP + dry straw mulch / acre",
                    "estimated_cost_inr": 340.0,
                    "soil_benefit_score": 94,
                },
            },
        ],
    },
    {
        "name": "Groundnut",
        "category": "Oilseed",
        "optimal_ph_min": 6.0,
        "optimal_ph_max": 7.0,
        "n_req": 25.0,
        "p_req": 50.0,
        "k_req": 45.0,
        "growth_stages": ["Emergence", "Flowering & Pegging", "Pod Formation", "Pod Maturation"],
        "pests": [
            {
                "name": "Tikka Leaf Spot (Cercospora spp.)",
                "type": "fungal",
                "symptoms": "Dark brown circular spots surrounded by bright yellow halos on leaflets causing premature defoliation.",
                "severity_indicators": "Defoliation >15% during pegging and pod-filling stages.",
                "chemical": {
                    "chemical_name": "Hexaconazole 5% EC",
                    "cibrc_max_dosage_per_acre": 400.0,
                    "unit": "ml/acre",
                    "waiting_period_days": 21,
                    "toxicity_warning": "Class III. Excess triazole application harms symbiotic Rhizobium root nodules.",
                    "estimated_cost_inr": 510.0,
                },
                "organic": {
                    "remedy_name": "Neem Oil + Panchagavya + Trichoderma",
                    "category": "bio-fungicide",
                    "preparation_guide": "Mix 600 ml Neem Oil, 6 L Panchagavya, and 1 kg Trichoderma viride in 200 L water with soap emulsifier.",
                    "application_method": "Spray at 35 and 55 days after sowing.",
                    "dosage_per_acre": "200 L bio-fungicide spray / acre",
                    "estimated_cost_inr": 290.0,
                    "soil_benefit_score": 95,
                },
            },
        ],
    },
    {
        "name": "Sugarcane",
        "category": "Cash Crop",
        "optimal_ph_min": 6.5,
        "optimal_ph_max": 7.5,
        "n_req": 250.0,
        "p_req": 100.0,
        "k_req": 120.0,
        "growth_stages": ["Germination", "Tillering", "Grand Growth", "Maturity"],
        "pests": [
            {
                "name": "Early Shoot Borer (Chilo infuscatellus)",
                "type": "insect",
                "symptoms": "Drying of central spindle ('dead heart') that pulls out easily with foul odor in 1–3 month old crop.",
                "severity_indicators": "Dead hearts exceeding 15% in tillering phase.",
                "chemical": {
                    "chemical_name": "Chlorantraniliprole 0.4% GR",
                    "cibrc_max_dosage_per_acre": 4.0,
                    "unit": "kg/acre",
                    "waiting_period_days": 45,
                    "toxicity_warning": "Class III. Granular soil application requires careful irrigation management to prevent leaching.",
                    "estimated_cost_inr": 1150.0,
                },
                "organic": {
                    "remedy_name": "Trichogramma chilonis + Trash Mulching",
                    "category": "bio-insecticide",
                    "preparation_guide": "Spread sugarcane trash mulch (5–7 cm thick) between rows to conserve moisture and release 20,000 Trichogramma chilonis eggs/acre (4 cards).",
                    "application_method": "Pin egg cards under leaf undersides at 30, 45, and 60 days after planting.",
                    "dosage_per_acre": "4 Tricho-cards + trash mulch / acre",
                    "estimated_cost_inr": 280.0,
                    "soil_benefit_score": 97,
                },
            },
        ],
    },
]


KNOWLEDGE_GUIDES = [
    {
        "title": "Neem Seed Kernel Extract (NSKE 5%) Preparation",
        "category": "Botanical Extract",
        "summary": "Broad-spectrum antifeedant and insect growth regulator effective against sucking pests, hoppers, and young caterpillars without harming pollinators.",
        "steps": [
            "Collect dried, clean neem seeds and decorticate to obtain 10 kg of neem kernels.",
            "Pound the kernels gently into a coarse powder (do not grind into a paste).",
            "Soak the powder in 20 L of clean water overnight (12 hours) in a plastic or earthen vessel.",
            "Stir vigorously in the morning until the solution turns milky white, then filter through a fine muslin cloth.",
            "Add 200 g of mild khadi/laundry soap dissolved in warm water as an emulsifier and dilute to 200 L for 1 acre.",
            "Spray during late evening hours; use within 24 hours of preparation."
        ],
        "target_crops": "Paddy, Tomato, Chilli, Cotton, Ragi, Pulses",
        "season_or_frequency": "Every 10–14 days at early pest incidence",
        "soil_impact": "Zero residue; biodegradable within 5–7 days; preserves earthworms & predators.",
    },
    {
        "title": "Jeevamrutha (Liquid Microbial Soil Enhancer)",
        "category": "Soil Regeneration",
        "summary": "Traditional fermented microbial culture that multiplies beneficial soil bacteria, fungi, and earthworms while improving NPK availability.",
        "steps": [
            "Take 200 L of water in a barrel placed in shade.",
            "Add 10 kg fresh desi cow dung and 10 L aged cow urine.",
            "Add 2 kg organic jaggery (or sweet fruit pulp) and 2 kg pulse flour (besan/gram flour).",
            "Add a handful (100 g) of undisturbed bund/forest soil as microbial inoculum.",
            "Stir clockwise twice daily for 48–72 hours; keep covered with a breathable jute sack.",
            "Apply 200 L per acre through irrigation water or soil drenching near the root zone."
        ],
        "target_crops": "All field crops, vegetables, and orchards",
        "season_or_frequency": "Once every 15–21 days with irrigation",
        "soil_impact": "Boosts soil organic carbon, stimulates native earthworms, and unlocks fixed P & K.",
    },
    {
        "title": "Trichoderma viride Enriched Farmyard Manure (FYM)",
        "category": "Bio-Fungicide",
        "summary": "Prevents soil-borne fungal diseases like wilt, root rot, damping-off, and early blight while strengthening root vigor.",
        "steps": [
            "Spread 100 kg of well-decomposed, moist (30–40% moisture) Farmyard Manure on a shaded clean floor.",
            "Mix 1 kg of Trichoderma viride talc formulation thoroughly into the FYM.",
            "Cover the heap with moist gunny bags or dry paddy straw to retain humidity.",
            "Turn the heap every 4–5 days and sprinkle water if it dries out; incubate for 15 days.",
            "Apply the enriched compost along crop rows or in planting pits before sowing/transplanting."
        ],
        "target_crops": "Tomato, Chilli, Potato, Groundnut, Ragi",
        "season_or_frequency": "Basal application before sowing/transplanting",
        "soil_impact": "Outcompetes Fusarium and Rhizoctonia pathogens; improves rhizosphere health.",
    },
    {
        "title": "Panchagavya (Bio-Stimulant & Immunity Booster)",
        "category": "Botanical & Bio-Input",
        "summary": "Five-product cow-based fermented formulation that enhances crop immunity, flowering, and resistance to foliar fungal diseases.",
        "steps": [
            "Mix 7 kg fresh cow dung and 1 kg cow ghee thoroughly and keep in a wide-mouthed mud/plastic container for 3 days.",
            "On day 4, add 10 L cow urine and 10 L water; stir twice daily for 15 days.",
            "Add 3 L cow milk, 2 L curd, 3 L tender coconut water, 3 kg jaggery, and 12 ripe mashed bananas.",
            "Stir twice a day for another 12–15 days until a sweet fermented aroma develops.",
            "Filter and dilute 300 ml Panchagavya in 10 L water (3% solution) for foliar spraying."
        ],
        "target_crops": "Ragi, Paddy, Tomato, Chilli, Vegetables",
        "season_or_frequency": "Every 15 days from vegetative to flowering stage",
        "soil_impact": "Increases leaf chlorophyll, beneficial phyllosphere microbes, and drought tolerance.",
    },
    {
        "title": "Multi-Crop Rotation & Trap Cropping Calendar",
        "category": "Regenerative Practice",
        "summary": "Breaks pest life cycles naturally and restores soil nitrogen using legume rotations and border trap crops.",
        "steps": [
            "Rotate heavy nitrogen feeders (Maize, Paddy, Tomato) with nitrogen-fixing legumes (Groundnut, Green Gram, Cowpea).",
            "Plant 1 row of African Marigold for every 14 rows of Tomato/Chilli to trap Helicoverpa fruit borers and suppress root-knot nematodes.",
            "Sow Castor or Maize as a 2-row border crop around Cotton and Chilli to attract Spodoptera moths away from the main crop.",
            "Incorporate green manure crops (Sunhemp or Dhaincha) at 45 days before flowering to add 40–60 kg N/ha naturally."
        ],
        "target_crops": "All Kharif and Rabi cropping systems",
        "season_or_frequency": "Seasonal crop planning (Kharif / Rabi / Summer)",
        "soil_impact": "Reduces synthetic N requirement by 25–35% and cuts pest pressure by up to 50%.",
    },
    {
        "title": "Dashaparni Ark (10-Leaf Botanical Broad-Spectrum Repellent)",
        "category": "Botanical Extract",
        "summary": "Potent farmer-made herbal extract effective against thrips, mites, aphids, and caterpillars when single-herb sprays are insufficient.",
        "steps": [
            "Collect 2 kg each of 10 locally available bitter/aromatic leaves (Neem, Custard Apple, Papaya, Karanj, Tulsi, Nirgundi, etc.).",
            "Crush the leaves and place in a 200 L drum with 10 L cow urine, 2 kg cow dung, 500 g crushed garlic, and 500 g green chilli.",
            "Top up with 170 L water and ferment in shade for 30 days, stirring daily.",
            "Strain through cloth; store in airtight cans for up to 6 months.",
            "Dilute 5–6 L Dashaparni Ark in 200 L water and spray per acre."
        ],
        "target_crops": "Chilli, Cotton, Tomato, Potato, Vegetables",
        "season_or_frequency": "At 12–15 day intervals during pest outbreaks",
        "soil_impact": "Zero synthetic toxicity; safe for soil microfauna and groundwater.",
    },
]


def seed_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Crop).count() > 0:
            print("Database already seeded. Skipping duplicate seed.")
            return

        seeded_crops = []
        for crop_item in CROPS_DATA:
            crop = Crop(
                name=crop_item["name"],
                category=crop_item["category"],
                optimal_ph_min=crop_item["optimal_ph_min"],
                optimal_ph_max=crop_item["optimal_ph_max"],
                n_req=crop_item["n_req"],
                p_req=crop_item["p_req"],
                k_req=crop_item["k_req"],
                growth_stages=crop_item["growth_stages"],
            )
            db.add(crop)
            db.flush()

            for pest_item in crop_item["pests"]:
                pest = PestDisease(
                    name=pest_item["name"],
                    crop_id=crop.id,
                    type=pest_item["type"],
                    symptoms=pest_item["symptoms"],
                    severity_indicators=pest_item["severity_indicators"],
                )
                db.add(pest)
                db.flush()

                chem_data = pest_item["chemical"]
                chemical = ChemicalAdvisory(pest_id=pest.id, **chem_data)
                db.add(chemical)

                org_data = pest_item["organic"]
                organic = OrganicAlternative(pest_id=pest.id, **org_data)
                db.add(organic)
                db.flush()

                seeded_crops.append((crop, pest, chemical, organic))

        for guide_data in KNOWLEDGE_GUIDES:
            db.add(KnowledgeGuide(**guide_data))

        # Seed 3 initial advisory logs for immediate dashboard demo visibility
        sample_entries = [
            (0, 5.4, 85.0, 38.0, 55.0, "Acidic / Nutrient Deficient"),
            (2, 6.4, 92.0, 48.0, 52.0, "Optimal Balance"),
            (4, 7.8, 52.0, 30.0, 28.0, "Slightly Alkaline / Low N"),
        ]
        for idx, ph, n, p, k, status in sample_entries:
            if idx < len(seeded_crops):
                crop, pest, chem, org = seeded_crops[idx]
                db.add(
                    AdvisoryLog(
                        crop_id=crop.id,
                        pest_id=pest.id,
                        soil_ph=ph,
                        soil_n=n,
                        soil_p=p,
                        soil_k=k,
                        recommended_chemical_id=chem.id,
                        recommended_organic_id=org.id,
                        soil_health_status=status,
                    )
                )

        db.commit()
        print(
            f"Seeded {len(CROPS_DATA)} crops, {len(seeded_crops)} pests/remedies, "
            f"and {len(KNOWLEDGE_GUIDES)} knowledge guides successfully."
        )
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
