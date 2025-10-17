def recommend_dosage(drugs, age):
    recommendations = {}
    for drug in drugs:
        if age < 12:
            dose = "Use pediatric formulation"
        elif age > 65:
            dose = "Lower dosage recommended due to metabolism"
        else:
            dose = "Standard adult dosage"
        recommendations[drug] = dose
    return recommendations
