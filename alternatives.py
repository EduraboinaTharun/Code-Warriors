def suggest_alternatives(drugs):
    alt_dict = {
        "Aspirin": ["Clopidogrel", "Paracetamol"],
        "Warfarin": ["Apixaban", "Rivaroxaban"]
    }
    alternatives = {}
    for drug in drugs:
        alternatives[drug] = alt_dict.get(drug, ["No known alternatives"])
    return alternatives
