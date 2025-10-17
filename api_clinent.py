import requests

BACKEND_URL = "http://127.0.0.1:8000/analyze"

def analyze_text(text, age):
    payload = {"text": text, "age": age}
    response = requests.post(BACKEND_URL, json=payload)
    return response.json()
