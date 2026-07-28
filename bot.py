import os
import time
import threading
import requests
from flask import Flask

# --- MINI SERVIDOR WEB PARA O UPTIMEROBOT E RENDER ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot de futebol está 100% ativo!", 200

def rodar_servidor():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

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

# Inicia o servidor web em segundo plano
threading.Thread(target=rodar_servidor, daemon=True).start()

print("Bot e Servidor Web iniciados...")
enviar_mensagem("🤖 *Agente de Alertas Ativado e Monitorando!*")

# Loop principal de monitoramento
while True:
    time.sleep(60)
