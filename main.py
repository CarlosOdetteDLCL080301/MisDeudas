from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from config import RENDER_EXTERNAL_URL
from services import telegram_service
from services.bot_handler import procesar_mensaje

app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Configuración inicial del webhook
    webhook_url = f"{RENDER_EXTERNAL_URL}/webhook"
    telegram_service.configurar_webhook(webhook_url)
    yield

app.router.lifespan_context = lifespan

@app.get("/")
def home():
    return {"mensaje": "¡El servidor del bot financiero está en línea!"}

@app.post("/webhook")
async def telegram_webhook(request: Request):
    data = await request.json()
    
    if "message" in data and "text" in data["message"]:
        chat_id = data["message"]["chat"]["id"]
        texto = data["message"]["text"]
        
        # Delegamos toda la lógica al handler
        procesar_mensaje(chat_id, texto)
        
    return {"status": "ok"}