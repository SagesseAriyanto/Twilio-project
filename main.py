from twilio.rest import Client
from dotenv import load_dotenv
import requests
import os
from datetime import datetime, timedelta
load_dotenv()

def get_count():
    sheety_url = os.getenv('SHEETY_URL')
    sheety_auth = os.getenv('SHEETY_AUTH')
    header = {
        "Authorization": sheety_auth
    }
    response = requests.get(sheety_url, headers=header)
    if response.status_code == 200:
        data = response.json()
        users = data.get('users', [])
        week_ago = datetime.now() - timedelta(days=7)

        weekly_count = 0
        for user in users:
            message_date = user.get('date', '')
            if message_date:
                try:
                    message_date = datetime.strptime(message_date, "%Y-%m-%d")
                    if message_date >= week_ago:
                        weekly_count += 1
                except ValueError:
                    continue
        return weekly_count
    return 0

def send_weekly_summary():
    weekly_count = get_count()
    if weekly_count == 0:
        message_text = "📊 Weekly Summary: No new messages this week."
    elif weekly_count == 1:
        message_text = "📊 Weekly Summary: 1 new message received this week!"
    else:
        message_text = f"📊 Weekly Summary: {weekly_count} new messages received this week!"

    TWILIO_SID = os.getenv("TWILIO_SID")
    TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
    PHONE_NUMBER = os.getenv("PHONE_NUMBER")

    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        from_=TWILIO_PHONE_NUMBER,
        body=message_text,
        to=PHONE_NUMBER
    )

if __name__ == "__main__":
    send_weekly_summary()