import os
import smtplib
from email.message import EmailMessage
from config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, EMAIL_FROM, EMAIL_TO


def build_email_subject(start_date, end_date):
    start_str = start_date.strftime("%d-%m-%Y")
    end_str = end_date.strftime("%d-%m-%Y")
    return f"Reporte IVR Call Center 4000 - {start_str} al {end_str}"


def build_email_body(start_date, end_date):
    start_str = start_date.strftime("%d-%m-%Y")
    end_str = end_date.strftime("%d-%m-%Y")

    body = f"""
Estimados,

Se adjunta el reporte automático del servicio IVR para el Call Center 4000.

Período informado: {start_str} al {end_str}

Saludos cordiales.
"""
    return body.strip()


def send_email_with_attachment(file_path, start_date, end_date):
    recipients = [email.strip() for email in EMAIL_TO.split(",") if email.strip()]

    msg = EmailMessage()
    msg["Subject"] = build_email_subject(start_date, end_date)
    msg["From"] = EMAIL_FROM
    msg["To"] = ", ".join(recipients)
    msg.set_content(build_email_body(start_date, end_date))

    file_name = os.path.basename(file_path)

    with open(file_path, "rb") as f:
        file_data = f.read()

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename=file_name
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(SMTP_USER, SMTP_PASS)
        smtp.send_message(msg)