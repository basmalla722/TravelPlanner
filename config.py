import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
GEMINI_TEMPERATURE = float(os.getenv("GEMINI_TEMPERATURE", "0.7"))

SHEET_ID = os.getenv("SHEET_ID")
GOOGLE_CREDENTIALS = os.getenv("GOOGLE_CREDENTIALS")

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")
N8N_SAVE_WEBHOOK_URL = os.getenv("N8N_SAVE_WEBHOOK_URL")
N8N_WEBHOOK_HEADER_NAME = os.getenv("N8N_WEBHOOK_HEADER_NAME")
N8N_WEBHOOK_HEADER_VALUE = os.getenv("N8N_WEBHOOK_HEADER_VALUE")