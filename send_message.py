import os
import requests
from dotenv import load_dotenv

load_dotenv()

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
CHANNEL_ID = "C0AQW6GBCS0"

url = "https://slack.com/api/chat.postMessage"

headers = {
    "Authorization": f"Bearer {SLACK_BOT_TOKEN}",
    "Content-Type": "application/json; charset=utf-8"
}

data = {
    "channel": CHANNEL_ID,
    "text": "こんにちは！ちえのSlack APIテスト🔥"
}

response = requests.post(url, headers=headers, json=data)
print(response.json())