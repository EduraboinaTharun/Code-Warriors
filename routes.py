from fastapi import APIRouter, Body
from .nlp_utils import extract_drug_info
from .drug_interaction import check_interactions
from .dosage_recommendation import recommend_dosage
from .alternatives import suggest_alternatives

router = APIRouter()

@router.post("/analyze")
async def analyze_prescription(data: dict = Body(...)):
    """
    Input example:
    {
        "text": "Patient (age 65) taking Aspirin 75mg daily and Warfarin 5mg"
    }
    """
    text = data["text"]
    age = data.get("age", 40)

    extracted = extract_drug_info(text)
    interactions = check_interactions(extracted)
    dosages = recommend_dosage(extracted, age)
    alternatives = suggest_alternatives(extracted)

    return {
        "extracted": extracted,
        "interactions": interactions,
        "dosages": dosages,
        "alternatives": alternatives
    }
