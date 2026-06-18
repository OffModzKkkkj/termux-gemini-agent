import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('GEMINI_API_KEY')

def chat_with_gemini(prompt):
    if not API_KEY:
        return "Erro: GEMINI_API_KEY não configurada no arquivo .env"
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"
    
    headers = {
        'Content-Type': 'application/json'
    }
    
    data = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return result['candidates'][0]['content']['parts'][0]['text']
    except Exception as e:
        return f"Erro na chamada da API: {e}"

if __name__ == "__main__":
    print("🚀 Gemini Ultraleve (REST) iniciado.")
    print("Digite 'sair' para encerrar.")
    while True:
        user_input = input("\nVocê: ")
        if user_input.lower() == 'sair':
            break
        
        response = chat_with_gemini(user_input)
        print(f"\nGemini: {response}")
