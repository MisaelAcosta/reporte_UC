import os
from dotenv import load_dotenv

load_dotenv()

CDR_HOST = os.getenv("CDR_HOST")
CDR_PORT = int(os.getenv("CDR_PORT", 3306))
CDR_NAME = os.getenv("CDR_NAME")
CDR_USER = os.getenv("CDR_USER")
CDR_PASS = os.getenv("CDR_PASS")

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")

EMAIL_FROM = os.getenv("EMAIL_FROM")
EMAIL_TO = os.getenv("EMAIL_TO")