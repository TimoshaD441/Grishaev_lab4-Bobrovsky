import os
from dotenv import load_dotenv
import telebot


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("Нет токена бота")
# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    pass
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
