import os
import time
import requests

# --- SUAS CHAVES E TOKENS ---
API_FOOTBALL_KEY = "d9ebe8689281533a88d45eaad7223724"
TELEGRAM_BOT_TOKEN = "7891553456:AAEkyKAvTRYZcyaq6jVa-hyMKDtPuIFPjlw"
TELEGRAM_CHAT_ID = "5866349902"

def enviar_mensagem(texto):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": texto, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Erro ao enviar mensagem: {e}")

print("Bot iniciado com sucesso!")
enviar_mensagem("🤖 *Agente de Alertas Ativado e Monitorando!*")

while True:
    # O bot fica ativo em segundo plano
    time.sleep(60)
