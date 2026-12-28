import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Carregar variáveis de ambiente
load_dotenv()

# Obter chave
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key dont found.")

# Criar cliente
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=15000,
        retry_options=types.HttpRetryOptions(attempts=1)
    )
)

print("Conecting to gemini...")

# Enviar solicitação para o modelo Gemini
def send_message(message):
    try:
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=message,
            store=False
        )

    except Exception as erro:
        print("Error:", type(erro).__name__)
        print(erro)
        return None

    else:
        print("Response received!")
        return (response.output_text)


# //// Conversation loop and history saving ////

#history
import json

history = {}
json_history = {}


#loop
while True:
    message = input("You: ")

    if message.lower() in ["sair", "exit", "quit"]:
        print("Encerrando a conversa...")
        break

    current = send_message(message)
    if current:
        print("Gemini:", current)

    else:
        print("Nenhuma resposta recebida do Gemini.")

    