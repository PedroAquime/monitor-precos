import os
import requests
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def enviar_mensagem(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    resposta = requests.post(url, data={"chat_id": CHAT_ID, "text": texto})
    return resposta.ok


if __name__ == "__main__":
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    dados = requests.get(url).json()
    print(dados)