
# Python Email Automation System – Version 4

## Project Overview

The Python Email Automation System is a project designed to automate the process of sending scheduled emails to multiple recipients.

Version 4 introduces Google Sheets integration, allowing the application to retrieve staff information and scheduled email details from an online Google Spreadsheet.

Instead of manually entering recipient information into the Python application, users can manage staff schedules directly from Google Sheets. The Python application reads the spreadsheet, schedules emails, sends personalized HTML notifications, and updates the spreadsheet after successful email submission.

The project uses Python, Gmail SMTP, Google Sheets API, and APScheduler.

---

## Features

- Automated email sending using Gmail SMTP.
- Personalized emails using recipient names and messages.
- HTML email templates.
- Company logo embedded directly inside emails.
- Company name, sender name, and contact information.
- Scheduling emails for specific dates and times.
- Integration with Google Sheets.
- Automatic retrieval of staff information.
- Automatic spreadsheet status updates.
- Secure storage of email credentials using environment variables.
- Google service account authentication.
- Error handling for email and spreadsheet operations.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Gmail SMTP | Sending emails |
| Google Sheets API | Accessing spreadsheet data |
| gspread | Communicating with Google Sheets |
| google-auth | Google service account authentication |
| APScheduler | Scheduling emails |
| Mail-related Python libraries | Creating and formatting emails |
| python-dotenv | Loading environment variables |
| HTML | Designing email templates |

---

## Project Structure

```text
version_4/
│
├── credentials/
│   └── service_account.json
│
├── email_templates/
│   ├── template.html
│   └── email_logo.png
│
├── .env
├── .gitignore
├── main.py
├── test_connection.py
└── README.md
```

### Folder and File Explanation

**1. credentials/**

Contains the Google service account credentials used to authenticate the application with Google Sheets.

- `service_account.json`: Contains the credentials generated from Google Cloud.

This file is private and must never be uploaded to a public repository.

**2. email_templates/**

Contains the files used to design outgoing emails.

- `template.html`: The HTML structure and design of the email.
- `email_logo.png`: The company logo embedded inside the email.

**3. .env**

Stores sensitive configuration details, including Gmail credentials and company information.

**4. .gitignore**

Prevents sensitive files and unnecessary Python files from being tracked by Git.

**5. main.py**

The main application file. It connects to Google Sheets, retrieves staff schedules, schedules emails, sends notifications, and updates spreadsheet statuses.

**6. test_connection.py**

A separate script used to test the connection between Python and Google Sheets.

**7. README.md**

Contains the project documentation and setup instructions.

---

## Requirements

Before running this project, ensure you have:

- Python installed.
- A Gmail account.
- A Gmail App Password.
- A Google account.
- A Google Cloud project.
- Google Sheets API enabled.
- A Google service account with access to the spreadsheet.
- An internet connection.

---

## Installation

### 1. Clone the Repository

Clone the project repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the Version 4 directory:

```bash
cd version_4
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

Install the required packages:

```bash
pip install gspread google-auth apscheduler python-dotenv
```

---

## Gmail Configuration

### 1. Enable 2-Step Verification

Open your Google Account security settings and enable 2-Step Verification.

### 2. Generate an App Password

Generate a Gmail App Password for the application.

Use this App Password instead of your normal Gmail account password.

### 3. Configure the .env File

Create a `.env` file in the Version 4 root directory.

Add the following configuration:

```env
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_PASSWORD=your_16_character_app_password

SENDER_NAME=Your Name
SENDER_PHONE=+234XXXXXXXXXX

COMPANY_NAME=Your Company Name
```

Replace the example values with your actual information.

**Security Note:** Never share your Gmail App Password or upload your `.env` file to GitHub.

---

## Google Sheets Configuration

Version 4 uses Google Sheets as its staff scheduling database.

### 1. Create a Google Cloud Project

Visit:

https://console.cloud.google.com/

Create a Google Cloud project for the application.

### 2. Enable Google Sheets API

Open the API Library and enable:

Google Sheets API.

### 3. Create a Service Account

Navigate to:

Google Cloud Console → IAM & Admin → Service Accounts.

Create a service account for the application.

### 4. Generate a JSON Key

Generate a JSON key for the service account and download it.

Create a `credentials` folder inside Version 4.

Place the downloaded file inside the folder and name it:

```text
service_account.json
```

The expected path is:

```text
version_4/credentials/service_account.json
```

### 5. Share Your Google Spreadsheet

Open your Google Spreadsheet.

Copy the service account email address from Google Cloud.

Share the spreadsheet with that email address and grant it Editor access.

This allows the Python application to read staff schedules and update email statuses.

---

## Google Spreadsheet Structure

Create an online Google Spreadsheet with the following column headings:

| Column | Heading | Description |
|---|---|---|
| A | Staff ID | Unique staff identifier |
| B | Staff Name | Name of the staff member |
| C | Email | Recipient's email address |
| D | Message | Personalized email message |
| E | Scheduled Date | Date the email should be sent |
| F | Scheduled Time | Time the email should be sent |
| G | Status | Current email status |

### Example Spreadsheet Data

| Staff ID | Staff Name | Email | Message | Scheduled Date | Scheduled Time | Status |
|---|---|---|---|---|---|---|
| ST001 | John | john@example.com | Your shift is approaching. | 2026-12-10 | 08:00 | Pending |
| ST002 | Mary | mary@example.com | Your afternoon shift is approaching. | 2026-12-10 | 13:00 | Pending |

### Spreadsheet Rules

- Dates should use the `YYYY-MM-DD` format.
- Times should use the 24-hour `HH:MM` format.
- New emails should have their status set to `Pending`.
- Successfully submitted emails are marked as `Sent`.
- Rows with a `Sent` status are not scheduled again.
- Past scheduled times are skipped.

---

## Testing the Google Sheets Connection

Before running the main application, you can test the Google Sheets connection.

Open your `test_connection.py` file and configure the spreadsheet ID.

The spreadsheet ID is the unique value found between `/d/` and `/edit` in the Google Sheets URL.

For example:

```text
https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit
```

Run:

```bash
python test_connection.py
```

A successful connection should display the spreadsheet name and its records.

---

## Running the Application

After completing the configuration:

1. Confirm that your `.env` file is configured.
2. Confirm that your Google service account credentials are in the correct folder.
3. Confirm that your spreadsheet is shared with the service account.
4. Add staff schedules to Google Sheets.
5. Set the status of new schedules to `Pending`.

Run the application:

```bash
python main.py
```

The application will:

1. Connect to Google Sheets.
2. Retrieve staff records.
3. Identify records marked as `Pending`.
4. Read their scheduled dates and times.
5. Skip schedules that are already in the past.
6. Register future emails with APScheduler.
7. Send emails when their scheduled times arrive.
8. Update the corresponding spreadsheet status to `Sent` after successful email submission.

---

## How Email Scheduling Works

Version 4 uses APScheduler to schedule emails for specific dates and times.

For each eligible spreadsheet record, the application creates a scheduled job.

The job contains the recipient's information, spreadsheet row number, and scheduled time.

When the scheduled time arrives, the application sends the email.

The scheduler uses a date-based trigger, meaning each email is scheduled for one specific date and time.

---

## How the Email Template Works

The application uses an HTML email template to produce professional notifications.

The template contains dynamic placeholders that are replaced with information retrieved from Google Sheets and the application's environment configuration.

Examples include:

| Placeholder | Description |
|---|---|
| `{{company_name}}` | Company name |
| `{{recipient_name}}` | Recipient's name |
| `{{message}}` | Personalized message |
| `{{sender_name}}` | Sender's name |
| `{{phone}}` | Company or sender phone number |
| `{{scheduled_date}}` | Scheduled date |
| `{{scheduled_time}}` | Scheduled time |

The company logo is embedded into the email using a Content-ID (CID) reference.

This allows the logo to appear inside the email rather than as a separate downloadable attachment.

---

## Spreadsheet Status Management

The application updates the Status column after an email has been successfully submitted to Gmail's SMTP server.

The statuses currently used are:

| Status | Meaning |
|---|---|
| Pending | Email is waiting to be scheduled |
| Sent | Email was successfully submitted to the SMTP server |

If an email cannot be submitted, its status is not changed to `Sent`.

**Important:** A `Sent` status confirms successful SMTP submission. It does not guarantee that the recipient's email provider delivered the message to their inbox.

---

## Error Handling

The application handles common errors, including:

- Invalid or missing Gmail credentials.
- Google Sheets connection failures.
- Missing service account credentials.
- Email sending failures.
- Spreadsheet update failures.
- Invalid date or time values.

Check the terminal output for error messages when troubleshooting.

---

## Important Limitations

The current version has some operational limitations:

1. **Application must remain running:** The computer and Python application must stay running for scheduled emails to be sent.

2. **Internet connection required:** Google Sheets and Gmail SMTP require an active internet connection.

3. **Schedules are loaded at startup:** New spreadsheet entries added after the application starts are not automatically detected. Restart the application to load new schedules.

4. **No persistent job storage:** Scheduled jobs are held in memory. Restarting the application requires schedules to be loaded again from Google Sheets.

5. **Possible duplicate sending:** If an email is accepted by Gmail but the spreadsheet update fails, its status may remain `Pending`. Restarting the application could schedule it again.

6. **Email delivery is not guaranteed:** Successful SMTP submission does not confirm inbox delivery.

These limitations can be addressed in future versions.

---

## Security Practices

The application uses several security practices:

- Environment variables for sensitive Gmail configuration.
- Google service account authentication.
- Restricted access to Google Sheets.
- `.gitignore` to protect sensitive files.
- Gmail App Password instead of a normal account password.

Never upload these files to a public GitHub repository:

```text
.env
credentials/service_account.json
```

---

## Future Improvements

Possible improvements for future versions include:

- Automatically detecting new spreadsheet entries.
- Supporting multiple email templates.
- Adding email retry mechanisms.
- Adding more detailed delivery and failure reports.
- Integrating Google Apps Script.
- Adding automatic schedule monitoring.
- Deploying the application to a cloud server.
- Supporting multiple companies and departments.
- Adding an administrative dashboard.

---

## Version History

| Version | Features |
|---|---|
| Version 1 | Basic Python email automation using Gmail SMTP |
| Version 2 | HTML email templates and inline company logo |
| Version 3 | Scheduled emails using specific date/time and delay |
| Version 4 | Google Sheets integration and automated staff notifications |

---

## Author

**Python Email Automation System**

Developed as a practical Python automation project to explore email automation, scheduling, API integration, and Google Workspace automation.

---

## License

This project is intended for learning and development purposes. Add a license file if you intend to distribute it publicly.
