import os
import random
import requests

# Load environment variables
TELEGRAM_BOTS = [
    {
        'token': os.environ.get('BOT1_TOKEN', ''),
        'chat_id': os.environ.get('CHAT_ID1', '')
    },
    {
        'token': os.environ.get('BOT2_TOKEN', ''),
        'chat_id': os.environ.get('CHAT_ID2', '')
    },
    {
        'token': os.environ.get('BOT3_TOKEN', ''),
        'chat_id': os.environ.get('CHAT_ID3', '')
    },
    {
        'token': os.environ.get('BOT4_TOKEN', ''),
        'chat_id': os.environ.get('CHAT_ID4', '')
    },
    {
        'token': os.environ.get('BOT5_TOKEN', ''),
        'chat_id': os.environ.get('CHAT_ID5', '')
    }
]

def send_telegram_message(message):
    """Send message to all configured Telegram bots."""
    success = False
    for bot in TELEGRAM_BOTS:
        token = bot['token']
        chat_id = bot['chat_id']
        if not token or not chat_id:
            continue  # skip if not configured
        url = f'https://api.telegram.org/bot{token}/sendMessage'
        payload = {
            'chat_id': chat_id,
            'text': message,
            'parse_mode': 'HTML'
        }
        try:
            r = requests.post(url, json=payload, timeout=10)
            if r.ok:
                success = True
        except Exception:
            continue
    return success

def generate_verification_code():
    return str(random.randint(100000, 999999))