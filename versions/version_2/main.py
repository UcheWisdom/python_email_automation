
import html
import os
import smtplib
import ssl

from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


# Retrieve Gmail credentials and defaults from .env
sender_email = os.getenv("EMAIL_ADDRESS")
app_password = os.getenv("EMAIL_PASSWORD")

env_sender_name = os.getenv("SENDER_NAME")
env_sender_phone = os.getenv("SENDER_PHONE")
env_company_name = os.getenv("COMPANY_NAME")


# Validate Gmail credentials
if not sender_email or not app_password:
    raise ValueError("Gmail credentials are missing from .env")


# Collect email information
recipient_email = input("Recipient email: ").strip()
recipient_name = input("Recipient name: ").strip()

sender_name_input = input(
    f"Sender name [{env_sender_name or ''}]: "
).strip()
sender_name = sender_name_input or env_sender_name

company_name_input = input(
    f"Company name [{env_company_name or ''}]: "
).strip()
company_name = company_name_input or env_company_name

phone_input = input(
    f"Company phone number [{env_sender_phone or ''}]: "
).strip()
phone = phone_input or env_sender_phone

email_message = input("Enter your message: ").strip()


# Validate required information
if not all([
    recipient_email,
    recipient_name,
    sender_name,
    company_name,
    phone,
    email_message
]):
    raise ValueError(
        "Missing required email fields or .env values "
        "(SENDER_NAME, SENDER_PHONE, COMPANY_NAME)."
    )


# Locate the HTML template and company logo
templates_dir = BASE_DIR / "email_templates"

template_path = templates_dir / "template.html"
logo_path = templates_dir / "email_logo.png"


# Check whether required files exist
if not template_path.exists():
    raise FileNotFoundError(
        f"Email template not found: {template_path}"
    )

if not logo_path.exists():
    raise FileNotFoundError(
        f"Logo file not found: {logo_path}"
    )


# Read the HTML template
template = template_path.read_text(encoding="utf-8")


# Replace HTML placeholders with actual information
replacements = {
    "{{company_name}}": html.escape(company_name),
    "{{recipient_name}}": html.escape(recipient_name),
    "{{sender_name}}": html.escape(sender_name),
    "{{message}}": html.escape(email_message),
    "{{phone}}": html.escape(phone),
    "{{company_email}}": html.escape(sender_email),
}


# Apply all placeholder replacements
html_body = template

for placeholder, value in replacements.items():
    html_body = html_body.replace(placeholder, value)


# Create the email message
message = EmailMessage()

message["Subject"] = "Automated Email Notification"
message["From"] = sender_email
message["To"] = recipient_email


# Add plain-text fallback
message.set_content(
    f"Hello, {recipient_name}!\n\n"
    f"{email_message}\n\n"
    f"Thank you for your attention.\n\n"
    f"Best regards,\n{sender_name}"
)


# Add HTML version of the email
message.add_alternative(html_body, subtype="html")


# Embed the company logo inside the HTML email
html_part = message.get_body(preferencelist=("html",))

html_part.add_related(
    logo_path.read_bytes(),
    maintype="image",
    subtype="png",
    cid="<company_logo>",
)


# Connect to Gmail and send the email
try:
    context = ssl.create_default_context()

    with smtplib.SMTP("smtp.gmail.com", 587) as server:

        server.ehlo()

        server.starttls(context=context)

        server.ehlo()

        server.login(sender_email, app_password)

        server.send_message(message)

    print("HTML email sent successfully!")

except smtplib.SMTPAuthenticationError:
    print("Authentication failed. Check your Gmail credentials.")

except smtplib.SMTPException as error:
    print(f"Email sending failed: {error}")

except OSError as error:
    print(f"Connection or file error: {error}")
