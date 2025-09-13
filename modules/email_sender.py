import os
from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

# Load environment variables
load_dotenv()

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
EMAIL_USER = os.getenv("EMAIL_USER")  # Must be a verified sender in SendGrid


def send_email(subject: str, body: str, to_email: str) -> str:
    """
    Send an email using SendGrid.
    
    Args:
        subject (str): Email subject line
        body (str): Email body content (plain text)
        to_email (str): Recipient email address
    
    Returns:
        str: Success or error message
    """
    if not SENDGRID_API_KEY:
        return "❌ SendGrid API key not found in .env"

    if not EMAIL_USER:
        return "❌ Sender email not set or verified in .env"

    # Create the email message
    message = Mail(
        from_email=EMAIL_USER,
        to_emails=to_email,
        subject=subject,
        plain_text_content=body
    )

    try:
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)
        if response.status_code in [200, 202]:
            return f"✅ Email sent successfully to {to_email}"
        else:
            return f"⚠️ Failed to send email: Status {response.status_code}, Response {response.body}"
    except Exception as e:
        return f"❌ Error sending email: {str(e)}"
