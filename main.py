import os
import requests
from fastapi import FastAPI, Request
from supabase import create_client, Client
from dotenv import load_dotenv
from contextlib import asynccontextmanager

# En local leerá tu .env oculto; en Render usará las variables del panel
load_dotenv()
app = FastAPI()

# Obtenemos las credenciales
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Conectamos con Supabase y Telegram
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
TELEGRAM_API = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

# --- NUEVO: Automatización del Webhook ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Render nos proporciona RENDER_EXTERNAL_URL automáticamente. 
    # Si lo corres en tu computadora (local), usará el fallback.
    host_url = os.getenv("RENDER_EXTERNAL_URL", "https://mi-bot-financiero-dsc9.onrender.com")
    webhook_url = f"{host_url}/webhook"
    
    # El bot hace la petición por ti justo cuando despierta
    requests.get(f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/setWebhook?url={webhook_url}")
    
    yield # Aquí el servidor se queda encendido trabajando
# -----------------------------------------

@app.get("/")
def home():
    return {"mensaje": "¡El servidor del bot financiero está en línea!"}

@app.post("/webhook")
async def telegram_webhook(request: Request):
    data = await request.json() # Telegram nos manda el mensaje aquí
    
    # Verificamos que sea un mensaje de texto válido
    if "message" in data and "text" in data["message"]:
        chat_id = data["message"]["chat"]["id"]
        texto = data["message"]["text"].strip()
        
        # LOGICA: Si el mensaje empieza con un número (Ej. "36 desayuno")
        partes = texto.split(" ", 1) # Separa el número del texto
        
        if partes[0].isdigit() and len(partes) > 1:
            monto = float(partes[0])
            concepto = partes[1]
            
            try:
                # 1. Guardamos el gasto extra en Supabase
                # ATENCIÓN: Agregamos id_persona: 1 para cumplir con tu nueva BD
                supabase.table("transacciones").insert({
                    "id_persona": 1, 
                    "monto": monto, 
                    "concepto": concepto, 
                    "tipo": "Gasto Extra"
                }).execute()
                
                # 2. Le respondemos al usuario en Telegram
                mensaje_respuesta = f"✅ Registrado: ${monto} en {concepto}."
                requests.post(TELEGRAM_API, json={"chat_id": chat_id, "text": mensaje_respuesta})
                
            except Exception as e:
                # Si falla (por ejemplo, si no existe el id_persona 1), te avisará en Telegram
                requests.post(TELEGRAM_API, json={"chat_id": chat_id, "text": f"Error al guardar en BD: {e}"})
                
        # LOGICA: Si manda el comando "Deudas"
        elif texto.lower() == "deudas":
            requests.post(TELEGRAM_API, json={"chat_id": chat_id, "text": "Aquí irá tu reporte de deudas."})
            
        else:
            requests.post(TELEGRAM_API, json={"chat_id": chat_id, "text": "No te entendí. Intenta mandar algo como '36 cena'."})

    return {"status": "ok"}