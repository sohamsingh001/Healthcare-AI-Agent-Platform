import requests
import urllib.parse

BOT_TOKEN = "8323132422:AAGrkKUvTl8cTllEVuAc8zkKqXc4VKRBnoI"

def send_telegram_message(chat_id, message):
    chat_id = int(chat_id)
    encoded_message = urllib.parse.quote_plus(message)

    url = (
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        f"?chat_id={chat_id}&text={encoded_message}"
    )

 
    print("Telegram Reminder Sent ")   # 🔥 THIS IS KEY

    r = requests.get(url, timeout=10)
   # print("Telegram raw response:", r.text)
    return r.status_code == 200
