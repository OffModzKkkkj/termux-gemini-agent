import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('GEMINI_API_KEY')
if not API_KEY:
    raise ValueError("GEMINI_API_KEY não encontrada no arquivo .env")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel('gemini-pro')

def chat_with_gemini(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erro ao se comunicar com a API Gemini: {e}"

if __name__ == "__main__":
    print("Agente Gemini iniciado. Digite 'sair' para encerrar.")
    while True:
        user_input = input("Você: ")
        if user_input.lower() == 'sair':
            break
        
        response = chat_with_gemini(user_input)
        print(f"Gemini: {response}")
