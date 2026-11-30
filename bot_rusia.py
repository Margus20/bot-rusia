import os
import feedparser
import pytz
from datetime import datetime
import requests
from waha_python import WAHAClient

# Lee la configuración desde las variables de entorno de Render
WAHA_URL = os.environ.get("WAHA_URL")
WAHA_API_KEY = os.environ.get("WAHA_API_KEY")
GRUPO_ID = os.environ.get("GRUPO_ID")
MOSCU_TZ = pytz.timezone('Europe/Moscow')

client = WAHAClient(base_url=WAHA_URL, api_key=WAHA_API_KEY)

def obtener_clima():
    try:
        lat, lon = 55.75, 37.62
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m&timezone=Europe/Moscow"
        resp = requests.get(url, timeout=10).json()
        return resp['current']['temperature_2m']
    except Exception:
        return "N/D"

def obtener_titular():
    try:
        feed = feedparser.parse("https://actualidad.rt.com/rss")
        return feed.entries[0].title if feed.entries else "Sin noticias."
    except Exception:
        return "No se pudieron cargar las noticias."

def enviar_mensaje():
    hora = datetime.now(MOSCU_TZ).strftime("%H:%M")
    temp = obtener_clima()
    titular = obtener_titular()
    texto = (
        f"🇷🇺 **Rusia - Resumen**\n"
        f"🕒 Hora en Moscú: {hora} (MSK)\n"
        f"🌡️ Temperatura: {temp}°C\n"
        f"📰 Última hora: {titular}"
    )
    try:
        client.messages.send_text(session="default", chat_id=GRUPO_ID, text=texto)
        print("Mensaje enviado correctamente.")
    except Exception as e:
        print(f"Error al enviar: {e}")

if __name__ == "__main__":
    enviar_mensaje()
