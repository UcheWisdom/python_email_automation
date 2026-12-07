
import html
import os
import smtplib
import ssl

from datetime import datetime
from email.message import EmailMessage
from pathlib import Path

import gspread

from apscheduler.schedulers.blocking import BlockingScheduler
from dotenv import load_dotenv


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

sender_email = os.getenv("EMAIL_ADDRESS")
app_password = os.getenv("EMAIL_PASSWORD")

sender_name = os.getenv("SENDER_NAME")
sender_phone = os.getenv("SENDER_PHONE")
company_name = os.getenv("COMPANY_NAME")


if not sender_email or not app_password:
    raise ValueError("Gmail credentials are missing from .env")


if not all([sender_name, sender_phone, company_name]):
    raise ValueError("Company information is missing from .env")


# ==========================================
# 2. GOOGLE SHEETS CONFIGURATION
# ==========================================

CREDENTIALS_FILE = (
    BASE_DIR / "credentials" / "service_account.json"
)

SPREADSHEET_ID = "14DjZRYUC-rofvLVju98rzIT24aEtYUyrfInuD2V3bII"

if not CREDENTIALS_FILE.exists():
    raise FileNotFoundError("Google credentials file not found.")


# Authenticate with Google Sheets
client = gspread.service_account(
    filename=str(CREDENTIALS_FILE)
)

spreadsheet = client.open_by_key(SPREADSHEET_ID)

worksheet = spreadsheet.sheet1

print(f"Connected to: {spreadsheet.title}")


# ==========================================
# 3. EMAIL TEMPLATE CONFIGURATION
# ==========================================

templates_dir = BASE_DIR / "email_templates"

template_path = templates_dir / "template.html"
logo_path = templates_dir / "email_logo.png"

if not template_path.exists():
    raise FileNotFoundError("Email template not found.")

if not logo_path.exists():
    raise FileNotFoundError("Company logo not found.")

template = template_path.read_text(encoding="utf-8")

logo_data = logo_path.read_bytes()


# ==========================================
# 4. EMAIL SENDING FUNCTION
# ==========================================

def send_email(record, row_number, scheduled_time):

    recipient_email = str(record["Email"]).strip()
    recipient_name = str(record["Staff Name"]).strip()
    email_message = str(record["Message"]).strip()

    # Format scheduled date and time for the email
    formatted_date = scheduled_time.strftime("%A, %B %d, %Y")
    formatted_time = scheduled_time.strftime("%I:%M %p")

    # Dynamic template replacements
    replacements = {
        "{{company_name}}": html.escape(company_name),
        "{{recipient_name}}": html.escape(recipient_name),
        "{{sender_name}}": html.escape(sender_name),
        "{{message}}": html.escape(email_message),
        "{{phone}}": html.escape(sender_phone),
        "{{company_email}}": html.escape(sender_email),
        "{{scheduled_date}}": html.escape(formatted_date),
        "{{scheduled_time}}": html.escape(formatted_time),
    }

    html_body = template

    for placeholder, value in replacements.items():
        html_body = html_body.replace(placeholder, value)

    # Create email
    message = EmailMessage()

    message["Subject"] = "Shift Reminder"
    message["From"] = sender_email
    message["To"] = recipient_email

    # Plain-text version
    message.set_content(
        f"Shift Reminder\n\n"
        f"Hello, {recipient_name}!\n\n"
        f"{email_message}\n\n"
        f"Scheduled Shift:\n"
        f"Date: {formatted_date}\n"
        f"Time: {formatted_time}\n\n"
        f"Thank you.\n\n"
        f"Best regards,\n"
        f"{sender_name}"
    )

    # HTML version
    message.add_alternative(html_body, subtype="html")

    html_part = message.get_body(
        preferencelist=("html",)
    )

    # Embed company logo
    html_part.add_related(
        logo_data,
        maintype="image",
        subtype="png",
        cid="<company_logo>"
    )

    # ======================================
    # SEND EMAIL
    # ======================================

    try:

        context = ssl.create_default_context()

        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            server.ehlo()
            server.starttls(context=context)
            server.ehlo()

            server.login(sender_email, app_password)

            server.send_message(message)

        print(f"Email sent successfully to {recipient_email}")

    except (smtplib.SMTPException, OSError) as error:

        print(
            f"Email sending failed for {recipient_email}: {error}"
        )

        return

    # ======================================
    # UPDATE GOOGLE SHEETS
    # ======================================

    try:

        worksheet.update_cell(row_number, 7, "Sent")

        print(f"Spreadsheet row {row_number} updated.")

    except gspread.exceptions.GSpreadException as error:

        print(
            f"Email was submitted, but spreadsheet "
            f"update failed: {error}"
        )


# ==========================================
# 5. CREATE SCHEDULER
# ==========================================

scheduler = BlockingScheduler()


# ==========================================
# 6. READ GOOGLE SHEETS RECORDS
# ==========================================

records = worksheet.get_all_records()

scheduled_jobs = 0

print("\nReading staff schedules...\n")


# ==========================================
# 7. REGISTER PENDING EMAIL JOBS
# ==========================================

for row_number, record in enumerate(records, start=2):

    status = str(record["Status"]).strip().lower()

    if status != "pending":
        continue

    try:

        # Read staff information
        recipient_email = str(record["Email"]).strip()
        recipient_name = str(record["Staff Name"]).strip()
        email_message = str(record["Message"]).strip()

        date_value = str(record["Scheduled Date"]).strip()
        time_value = str(record["Scheduled Time"]).strip()

        if not all([
            recipient_email,
            recipient_name,
            email_message,
            date_value,
            time_value
        ]):
            print(f"Skipping row {row_number}: Missing information.")
            continue

        # Convert spreadsheet date and time into datetime
        scheduled_time = datetime.strptime(
            f"{date_value} {time_value}",
            "%Y-%m-%d %H:%M"
        )

        # Ignore schedules that have already passed
        if scheduled_time <= datetime.now():

            print(
                f"Skipping row {row_number}: "
                f"Scheduled time has passed."
            )
            continue

        # Register the scheduled email
        scheduler.add_job(
            send_email,
            trigger="date",
            run_date=scheduled_time,
            args=[record, row_number, scheduled_time],
            id=f"email_row_{row_number}",
            replace_existing=True
        )

        scheduled_jobs += 1

        print(
            f"Scheduled email for {recipient_name}: "
            f"{scheduled_time}"
        )

    except (ValueError, KeyError) as error:

        print(f"Skipping row {row_number}: {error}")


# ==========================================
# 8. START SCHEDULER
# ==========================================

print(f"\nTotal scheduled emails: {scheduled_jobs}")

if scheduled_jobs > 0:

    print("\nEmail automation is running.")
    print("Keep your computer and application running.")

    scheduler.start()

else:

    print("\nNo pending future emails found.")
    print("Scheduler was not started.")
