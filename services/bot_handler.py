from dao.transacciones_dao import TransaccionesDAO
from services.telegram_service import enviar_mensaje

def procesar_mensaje(chat_id: int, texto: str):
    texto = texto.strip()
    
    # LÓGICA: Gasto rápido (Ej. "36 desayuno")
    partes = texto.split(" ", 1)
    if partes[0].isdigit() and len(partes) > 1:
        registrar_gasto(chat_id, float(partes[0]), partes[1])
        return

    # LÓGICA: Comandos de texto
    comando = texto.lower()
    if comando == "deudas":
        enviar_mensaje(chat_id, "Aquí irá tu reporte de deudas.")
    elif comando == "ayuda":
        enviar_mensaje(chat_id, "Comandos disponibles: deudas, [monto] [concepto]")
    else:
        enviar_mensaje(chat_id, "No te entendí. Intenta mandar algo como '36 cena' o 'deudas'.")

def registrar_gasto(chat_id: int, monto: float, concepto: str):
    try:
        TransaccionesDAO.insertar_gasto(id_persona=1, monto=monto, concepto=concepto)
        enviar_mensaje(chat_id, f"✅ Registrado: ${monto} en {concepto}.")
    except Exception as e:
        enviar_mensaje(chat_id, f"Error al guardar en BD: {e}")