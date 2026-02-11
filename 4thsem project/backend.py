# backend.py
import requests
import json

API_KEY = "X8YRChMJjA1ivYKSAHOoeEf9gcnhfVaQPbCnaxHD"
API_URL = "https://api.cohere.ai/v1/chat"

def get_ayurvedic_medicine(disease):
    prompt = f"I have this health problem: {disease}. Suggest Ayurvedic medicines and natural remedies only."
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "command-r-plus",
        "message": prompt,
        "temperature": 0.7,
        "chat_history": []
    }

    response = requests.post(API_URL, headers=headers, data=json.dumps(body))

    if response.status_code == 200:
        data = response.json()
        return data.get('text', 'No response received.').strip()
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")