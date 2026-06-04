import requests
from config import TELEGRAM_API_URL

def enviar_mensaje(chat_id: int, texto: str):
    """Envía un mensaje de texto a un chat de Telegram."""
    url = f"{TELEGRAM_API_URL}/sendMessage"
    payload = {"chat_id": chat_id, "text": texto}
    
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Error enviando mensaje a Telegram: {e}")

def configurar_webhook(webhook_url: str):
    """Configura el webhook de Telegram al iniciar la app."""
    url = f"{TELEGRAM_API_URL}/setWebhook?url={webhook_url}"
    requests.get(url)