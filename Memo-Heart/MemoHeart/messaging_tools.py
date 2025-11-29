# Temporary variables for API credentials
TWILIO_ACCOUNT_SID = "YOUR_TWILIO_SID"
TWILIO_AUTH_TOKEN = "YOUR_TWILIO_TOKEN"
SENDGRID_API_KEY = "YOUR_SENDGRID_KEY"
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

def send_whatsapp(phone_number, message):
    """
    Simulates sending a WhatsApp message.
    """
    print(f"[WhatsApp Tool] Sending message to {phone_number}:")
    print(f"                Content: {message}")
    return True

def send_email(email_address, subject, body):
    """
    Simulates sending an email.
    """
    print(f"[Email Tool] Sending email to {email_address}:")
    print(f"             Subject: {subject}")
    print(f"             Body: {body}")
    return True

def send_telegram(username, message):
    """
    Simulates sending a Telegram message.
    """
    print(f"[Telegram Tool] Sending message to {username}:")
    print(f"                Content: {message}")
    return True
