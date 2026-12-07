
import gspread
from pathlib import Path


# Locate the credentials file
BASE_DIR = Path(__file__).resolve().parent

CREDENTIALS_FILE = (
    BASE_DIR / "credentials" / "service_account.json"
)


# Your Google Spreadsheet ID
SPREADSHEET_ID = "14DjZRYUC-rofvLVju98rzIT24aEtYUyrfInuD2V3bII"


# Authenticate using the service account
client = gspread.service_account(
    filename=str(CREDENTIALS_FILE)
)


# Open the Google Spreadsheet
spreadsheet = client.open_by_key(SPREADSHEET_ID)


# Select the first worksheet
worksheet = spreadsheet.sheet1


# Retrieve all spreadsheet records
records = worksheet.get_all_records()


# Display the results
print("Google Sheets connection successful!")

print(f"Spreadsheet name: {spreadsheet.title}")

print("\nSpreadsheet records:")

for record in records:
    print(record)
