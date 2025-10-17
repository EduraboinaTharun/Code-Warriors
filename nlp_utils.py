from transformers import pipeline
import os

def extract_drug_info(text):
    """Extract drug name, dosage, and frequency using Hugging Face NLP model."""
    model_name = os.getenv("HF_MODEL_NAME")
    nlp = pipeline("ner", model=model_name)
    entities = nlp(text)

    drugs = []
    for e in entities:
        if e['entity_group'] in ['DRUG', 'MEDICATION', 'CHEMICAL']:
            drugs.append(e['word'])
    return list(set(drugs))
