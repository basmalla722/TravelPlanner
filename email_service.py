import smtplib
import ssl
from email.message import EmailMessage

from config import EMAIL_USER, EMAIL_APP_PASSWORD
from text_utils import html_to_text


def send_itinerary_email(to, html):

    if not EMAIL_USER or not EMAIL_APP_PASSWORD:
        raise ValueError("Missing email credentials")

    message = EmailMessage()

    message["Subject"] = "Your SmartTour AI Itinerary"
    message["From"] = f"SmartTour AI <{EMAIL_USER}>"
    message["To"] = to

    message.set_content(html_to_text(html))

    message.add_alternative(html, subtype="html")

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=ssl.create_default_context(),
        timeout=30
    ) as smtp:

        smtp.login(EMAIL_USER, EMAIL_APP_PASSWORD)
        smtp.send_message(message)