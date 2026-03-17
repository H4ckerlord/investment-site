import random
import requests

# Telegram bot configurations (REPLACE WITH YOUR OWN TOKENS AND CHAT IDs)
TELEGRAM_BOTS = [
    {'token': '8538326839:AAFSjD7WvV8R7jC06H5oa-NGiqD2xry0oDc', 'chat_id': '6586114356'},
    {'token': 'BOT2_TOKEN', 'chat_id': 'CHAT_ID2'},
    {'token': 'BOT3_TOKEN', 'chat_id': 'CHAT_ID3'},
    {'token': 'BOT4_TOKEN', 'chat_id': 'CHAT_ID4'},
    {'token': 'BOT5_TOKEN', 'chat_id': 'CHAT_ID5'},
]

def send_telegram_message(message):
    """Send message to all configured Telegram bots."""
    success = False
    for bot in TELEGRAM_BOTS:
        url = f'https://api.telegram.org/bot{bot["token"]}/sendMessage'
        payload = {
            'chat_id': bot['chat_id'],
            'text': message,
            'parse_mode': 'HTML'
        }
        try:
            r = requests.post(url, json=payload, timeout=10)
            if r.ok:
                success = True
        except:
            continue
    return success

def generate_verification_code():
    return str(random.randint(100000, 999999))