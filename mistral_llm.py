# mistral_llm.py
import os
import requests
import certifi
from dotenv import load_dotenv
load_dotenv()

API_URL = "https://api.mistral.ai/v1/chat/completions"
API_KEY = os.getenv("MISTRAL_API_KEY")

print("MISTRAL_API_KEY loaded:", bool(os.getenv("MISTRAL_API_KEY")))

def call_mistral(messages, temperature=0.7, max_tokens=30000):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-large-latest",
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=30,
        verify=False
        # verify=certifi.where()
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]
