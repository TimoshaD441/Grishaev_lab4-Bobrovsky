import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
PROXY_URL = os.getenv("PROXY_URL")
if not TOKEN:
    raise ValueError("Нет токена бота")
if not PROXY_URL:
    print ("Не указан socks5 прокси в .env, вероятно бот зависнет по причине РКН")