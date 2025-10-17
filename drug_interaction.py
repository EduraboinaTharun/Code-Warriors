import pandas as pd
import os

def check_interactions(drugs):
    df = pd.read_csv(os.path.join("backend", "data", "interactions_db.csv"))
    flagged = []
    for d1 in drugs:
        for d2 in drugs:
            if d1 != d2:
                match = df[(df['drug1'] == d1) & (df['drug2'] == d2)]
                if not match.empty:
                    flagged.append({
                        "drug1": d1,
                        "drug2": d2,
                        "interaction": match.iloc[0]['interaction']
                    })
    return flagged
