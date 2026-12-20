import os

from dotenv import load_dotenv

load_dotenv(".env")

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

HOTEL_CONFIG = {
    "hotel_id": "<HOTEL_ID>",
    "name": "<HOTEL_NAME>",
    "timezone": "<TIMEZONE>",
    "agent_name": "<AGENT_NAME>",
    "welcome_message": "<WELCOME_MESSAGE>",
}