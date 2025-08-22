from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
PHONE_NUMBER = os.getenv("PHONE_NUMBER")

client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
message = client.messages.create(
    from_=TWILIO_PHONE_NUMBER,
    body='Hello from Twilio!',
    to=PHONE_NUMBER
)

print(message.sid)