:::writing{variant="document" id="82641"}
# Version 2: Professional HTML Email Automation

## 1. Project Overview

Version 2 upgrades the basic Gmail email sender developed in Version 1.

The main objective is to introduce professional HTML email templates, dynamic content replacement, company branding, and inline image embedding.

Unlike Version 1, where the email body was written directly inside Python, Version 2 separates the email design from the application logic.

Python handles the application logic, while HTML controls the appearance and structure of the email.

This separation makes the application easier to maintain, customize, and extend.

## 2. Objectives

The objectives of Version 2 are to:

- Send professionally formatted HTML emails.
- Separate email design from Python application logic.
- Retrieve default sender and company information from environment variables.
- Allow users to customize email information.
- Replace HTML placeholders dynamically.
- Embed a company logo directly inside an email.
- Provide a plain-text alternative for email clients that cannot display HTML.
- Maintain secure Gmail authentication through SMTP.

## 3. Features

| Feature | Description |
|---|---|
| Gmail SMTP integration | Sends emails through Gmail's SMTP server. |
| Environment variables | Retrieves credentials and company defaults from `.env`. |
| Dynamic email content | Allows users to customize email information. |
| HTML email templates | Uses an external HTML file to control email appearance. |
| Placeholder replacement | Replaces predefined placeholders with actual information. |
| Company branding | Displays company name and logo. |
| Inline image embedding | Embeds the company logo inside the email. |
| Plain-text fallback | Provides an alternative version for email clients that cannot display HTML. |
| Error handling | Handles common authentication, SMTP, and connection errors. |

## 4. Technologies and Libraries

| Technology/Library | Purpose |
|---|---|
| Python | Main programming language. |
| smtplib | Establishes an SMTP connection and sends emails. |
| ssl | Provides secure communication using TLS. |
| os | Retrieves environment variables. |
| html | Escapes special HTML characters. |
| pathlib | Manages file and directory paths. |
| python-dotenv | Loads environment variables from `.env`. |
| email.message | Creates and manages email messages. |
| HTML | Defines the email's structure and presentation. |
| Gmail SMTP | Provides the email-sending service. |

## 5. Project Structure

```text
version_2/
│
├── email_templates/
│   ├── template.html
│   └── email_logo.png
│
├── .env
├── main.py
└── README.md
```

### Explanation of the structure

**email_templates/**

Contains the files responsible for the email's appearance.

**template.html**

Contains the HTML structure, styling, and placeholders used to generate the email.

**email_logo.png**

Contains the company's logo, which is embedded inside the email.

**.env**

Stores sensitive credentials and default company information.

**main.py**

Contains the Python application logic responsible for collecting information, processing the HTML template, creating the email, and sending it.

**README.md**

Contains the project documentation.

---

# 6. Python Source Code Explanation

The main application file is `main.py`.

The following sections explain the purpose and operation of each part of the implementation.

## A. Importing the required libraries

```python
import html
import os
import smtplib
import ssl

from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv
```

**1. `import html`**

Imports Python's built-in HTML module.

In this project, we use it to escape special HTML characters before inserting user-provided information into the HTML email template.

For example, characters such as `<`, `>` and `&` are converted into safe HTML entities.

This helps prevent user-provided text from being interpreted as HTML markup.

**2. `import os`**

Imports Python's operating system module.

We use the `os.getenv()` function to retrieve information stored in environment variables.

This allows the application to access Gmail credentials and company information without hardcoding them into the Python source code.

**3. `import smtplib`**

Imports Python's built-in SMTP library.

SMTP stands for Simple Mail Transfer Protocol.

It is the protocol used by our application to communicate with Gmail's mail server and send emails.

**4. `import ssl`**

Imports Python's SSL module.

It provides security-related functionality for network communication.

We use it to create a secure TLS connection when communicating with Gmail.

**5. `from email.message import EmailMessage`**

Imports the `EmailMessage` class.

This class provides the functionality required to construct an email message.

It allows us to define the subject, sender, recipient, plain-text content, HTML content, and related images.

**6. `from pathlib import Path`**

Imports the `Path` class from Python's pathlib module.

It provides an object-oriented way to manage file and directory paths.

We use it to locate the HTML template and company logo.

**7. `from dotenv import load_dotenv`**

Imports the `load_dotenv()` function from the external `python-dotenv` library.

It allows Python to read environment variables from a `.env` file.

## B. Loading environment variables

```python
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
```

**Line 1: `BASE_DIR = Path(__file__).resolve().parent`**

Determines the absolute directory containing the current Python file.

Breaking it down:

- `__file__` represents the location of the current Python file.
- `Path()` converts that location into a Path object.
- `.resolve()` resolves it into an absolute path.
- `.parent` retrieves the directory containing the file.

The resulting directory is stored in `BASE_DIR`.

This makes file access more reliable even when the application is executed from a different working directory.

**Line 2: `load_dotenv(BASE_DIR / ".env")`**

Loads the environment variables from the `.env` file located inside the project directory.

The `/` operator is supported by pathlib and combines directory paths.

## C. Retrieving Gmail credentials and company information

```python
sender_email = os.getenv("EMAIL_ADDRESS")
app_password = os.getenv("EMAIL_PASSWORD")

env_sender_name = os.getenv("SENDER_NAME")
env_sender_phone = os.getenv("SENDER_PHONE")
env_company_name = os.getenv("COMPANY_NAME")
```

**1. `sender_email = os.getenv("EMAIL_ADDRESS")`**

Retrieves the Gmail address stored in the `EMAIL_ADDRESS` environment variable.

The retrieved value is stored in `sender_email`.

**2. `app_password = os.getenv("EMAIL_PASSWORD")`**

Retrieves the Gmail App Password from the environment variables.

This password is used to authenticate the application with Gmail.

**3. `env_sender_name = os.getenv("SENDER_NAME")`**

Retrieves the default sender's name from the `.env` file.

**4. `env_sender_phone = os.getenv("SENDER_PHONE")`**

Retrieves the default company phone number.

**5. `env_company_name = os.getenv("COMPANY_NAME")`**

Retrieves the default company name.

These values provide reusable defaults for the application.

## D. Validating Gmail credentials

```python
if not sender_email or not app_password:
    raise ValueError("Gmail credentials are missing from .env")
```

**Line 1: `if not sender_email or not app_password:`**

Checks whether the Gmail email address or App Password is missing.

The `or` operator means that if either condition is true, the code inside the `if` statement will execute.

**Line 2: `raise ValueError(...)`**

Raises a `ValueError` exception when the required Gmail credentials are unavailable.

This prevents the application from continuing without the information needed to authenticate with Gmail.

## E. Collecting email information

```python
recipient_email = input("Recipient email: ").strip()
recipient_name = input("Recipient name: ").strip()
```

**1. `recipient_email`**

Uses the `input()` function to request the recipient's email address.

The `.strip()` method removes unnecessary whitespace from the beginning and end of the entered value.

**2. `recipient_name`**

Requests the recipient's name and stores the result.

The `.strip()` method also removes unnecessary surrounding whitespace.

### Collecting the sender's name

```python
sender_name_input = input(
    f"Sender name [{env_sender_name or ''}]: "
).strip()

sender_name = sender_name_input or env_sender_name
```

**First section**

Requests the sender's name.

The `f` before the string allows us to insert the environment variable into the displayed prompt.

The expression `env_sender_name or ''` displays the saved name when available or an empty string when it is unavailable.

**Second section**

```python
sender_name = sender_name_input or env_sender_name
```

Uses Python's `or` operator to choose between two values.

If the user enters a sender name, that value is used.

If the user presses Enter without entering anything, the application uses the default sender name from `.env`.

This makes the application more convenient because the user does not have to enter the sender's details every time.

### Collecting the company name

```python
company_name_input = input(
    f"Company name [{env_company_name or ''}]: "
).strip()

company_name = company_name_input or env_company_name
```

Requests the company name.

If the user enters a new company name, the application uses it.

If the user presses Enter, the default company name stored in `.env` is used.

### Collecting the company phone number

```python
phone_input = input(
    f"Company phone number [{env_sender_phone or ''}]: "
).strip()

phone = phone_input or env_sender_phone
```

Requests the company's phone number.

The application uses the entered phone number when provided.

Otherwise, it falls back to the default phone number in `.env`.

### Collecting the email message

```python
email_message = input("Enter your message: ").strip()
```

Requests the message that will appear inside the email body.

The entered message is stored in `email_message`.

## F. Validating the required email information

```python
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
```

**`all()`**

The built-in `all()` function checks whether every item in an iterable is truthy.

In this project, it checks whether all the required email information is available.

If any required value is missing or empty, `all()` returns `False`.

**`not all()`**

The `not` operator reverses the result.

Therefore, the `if` statement executes when at least one required value is missing.

**`raise ValueError()`**

Raises an exception and stops normal execution when required information is unavailable.

This prevents the application from sending an incomplete email.

## G. Locating the HTML template and company logo

```python
templates_dir = BASE_DIR / "email_templates"

template_path = templates_dir / "template.html"
logo_path = templates_dir / "email_logo.png"
```

**1. `templates_dir`**

Defines the location of the `email_templates` directory.

It combines the project directory with the templates folder.

**2. `template_path`**

Creates the complete path to `template.html`.

**3. `logo_path`**

Creates the complete path to `email_logo.png`.

Using pathlib makes it easier to locate the required files without manually constructing operating-system-specific paths.

## H. Checking whether the required files exist

```python
if not template_path.exists():
    raise FileNotFoundError(
        f"Email template not found: {template_path}"
    )

if not logo_path.exists():
    raise FileNotFoundError(
        f"Logo file not found: {logo_path}"
    )
```

**1. `template_path.exists()`**

Checks whether the HTML template exists at the specified location.

**2. `logo_path.exists()`**

Checks whether the company logo exists.

**3. `raise FileNotFoundError()`**

Raises an exception when either required file cannot be found.

This helps identify missing files before the application attempts to construct the email.

## I. Reading the HTML template

```python
template = template_path.read_text(encoding="utf-8")
```

Reads the contents of the HTML template file.

The `read_text()` method retrieves the file contents as a string.

`encoding="utf-8"` specifies the character encoding used to read the file.

The retrieved HTML content is stored in the `template` variable.

Python can now process the HTML template without writing the entire design directly inside the Python file.

## J. Preparing dynamic placeholder replacements

```python
replacements = {
    "{{company_name}}": html.escape(company_name),
    "{{recipient_name}}": html.escape(recipient_name),
    "{{sender_name}}": html.escape(sender_name),
    "{{message}}": html.escape(email_message),
    "{{phone}}": html.escape(phone),
    "{{company_email}}": html.escape(sender_email),
}
```

This section creates a Python dictionary containing the HTML placeholders and their corresponding replacement values.

A dictionary stores information as key-value pairs.

In this implementation:

- The keys represent placeholders inside the HTML template.
- The values represent the actual information that will replace those placeholders.

For example:

```python
"{{company_name}}": html.escape(company_name)
```

The placeholder `{{company_name}}` is associated with the actual company name.

### Understanding `html.escape()`

The `html.escape()` function converts special HTML characters into HTML-safe representations.

For example:

| Original character | Escaped representation |
|---|---|
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |

This is important because the information entered by users should be displayed as text rather than interpreted as HTML markup.

The same process is applied to the recipient's name, sender's name, message, phone number, and company email.

## K. Applying the placeholder replacements

```python
html_body = template

for placeholder, value in replacements.items():
    html_body = html_body.replace(placeholder, value)
```

**Line 1: `html_body = template`**

Creates a variable that initially contains the original HTML template.

We use a separate variable so that the processed email body is kept distinct from the original template.

**Line 2: `for placeholder, value in replacements.items():`**

Starts a `for` loop that iterates through the dictionary.

The `.items()` method returns the dictionary's key-value pairs.

During each iteration:

- `placeholder` receives the current dictionary key.
- `value` receives its corresponding replacement value.

**Line 3: `html_body = html_body.replace(placeholder, value)`**

Uses Python's string `.replace()` method to replace the placeholder with its corresponding value.

The process repeats until all dictionary entries have been processed.

After the loop finishes, `html_body` contains the completed HTML email with the actual sender, recipient, company, and message information.

## L. Creating the email message

```python
message = EmailMessage()

message["Subject"] = "Automated Email Notification"
message["From"] = sender_email
message["To"] = recipient_email
```

**1. `message = EmailMessage()`**

Creates a new email message object.

The object will contain the information and content required to construct the email.

**2. `message["Subject"]`**

Sets the subject of the email.

**3. `message["From"]`**

Sets the sender's email address.

**4. `message["To"]`**

Sets the recipient's email address.

These fields form the basic email headers.

## M. Adding the plain-text fallback

```python
message.set_content(
    f"Hello, {recipient_name}!\n\n"
    f"{email_message}\n\n"
    f"Thank you for your attention.\n\n"
    f"Best regards,\n{sender_name}"
)
```

The `set_content()` method defines the plain-text version of the email.

This is important because not every email client displays HTML messages.

The application therefore provides a text-based alternative.

### Understanding the special characters

- `\n` represents a new line.
- `\n\n` creates a blank line between paragraphs.
- `f` allows Python variables to be inserted into the text.

The result is a readable plain-text version of the email.

## N. Adding the HTML version

```python
message.add_alternative(html_body, subtype="html")
```

Adds the processed HTML email as an alternative content format.

The `html_body` variable contains the completed HTML template.

The `subtype="html"` argument tells the email system that this alternative is HTML content.

The email now contains both plain-text and HTML alternatives.

## O. Embedding the company logo

```python
html_part = message.get_body(preferencelist=("html",))
```

Retrieves the HTML body part from the email message.

The `get_body()` method searches the message for the preferred content type.

Here, the preferred content type is HTML.

The resulting HTML message part is stored in `html_part`.

### Attaching the logo

```python
html_part.add_related(
    logo_path.read_bytes(),
    maintype="image",
    subtype="png",
    cid="<company_logo>",
)
```

This section embeds the company logo inside the HTML email.

**1. `html_part.add_related()`**

Adds a related resource to the HTML message.

Related resources are files that the HTML content references, such as inline images.

**2. `logo_path.read_bytes()`**

Reads the company logo as binary data.

Images are binary files, so `read_bytes()` is used instead of `read_text()`.

**3. `maintype="image"`**

Specifies that the attached resource is an image.

**4. `subtype="png"`**

Specifies the image format as PNG.

**5. `cid="<company_logo>"`**

Assigns a Content-ID to the embedded image.

Content-ID is an identifier that allows the HTML document to reference an image attached to the email.

### How Python and HTML connect

Python:

```python
cid="<company_logo>"
```

HTML:

```html
<img src="cid:company_logo" alt="Company Logo">
```

Both references must match.

The Python application attaches the image and assigns its Content-ID.

The HTML template uses that identifier to display the image in the appropriate position.

This method is called inline image embedding.

It avoids depending on a publicly accessible image URL.

## P. Establishing the Gmail connection

```python
try:
    context = ssl.create_default_context()
```

**1. `try:`**

Starts an exception-handling block.

It allows Python to handle certain errors that may occur during the operations inside the block.

**2. `context = ssl.create_default_context()`**

Creates a default SSL security context.

This context provides the security configuration used when establishing an encrypted connection.

## Q. Connecting to Gmail SMTP

```python
with smtplib.SMTP("smtp.gmail.com", 587) as server:
```

Creates an SMTP connection with Gmail.

- `smtplib.SMTP()` creates the SMTP client connection.
- `smtp.gmail.com` is Gmail's SMTP server.
- `587` is the port used for SMTP with STARTTLS.
- `server` stores the connection object.

The `with` statement manages the connection and automatically closes it when the block finishes.

### Introducing the application to Gmail

```python
server.ehlo()
```

Sends an EHLO command to identify the application to the SMTP server and discover its supported capabilities.

### Establishing encrypted communication

```python
server.starttls(context=context)
```

Requests an upgrade to an encrypted TLS connection.

This protects communication between the application and Gmail.

### Reintroducing the application

```python
server.ehlo()
```

Sends EHLO again after the TLS connection has been established.

This allows the client to discover the capabilities available over the secured connection.

## R. Authenticating with Gmail

```python
server.login(sender_email, app_password)
```

Authenticates the application with Gmail.

It uses:

- `sender_email`: The Gmail account.
- `app_password`: The Gmail App Password.

Gmail checks these credentials before allowing the application to send messages.

## S. Sending the email

```python
server.send_message(message)
```

Submits the constructed email message to Gmail's SMTP server.

The `message` object contains:

- Email subject.
- Sender address.
- Recipient address.
- Plain-text content.
- HTML content.
- Embedded company logo.

Gmail processes the message for delivery.

## T. Confirming successful submission

```python
print("HTML email sent successfully!")
```

Displays a success message after the SMTP server accepts the message for sending.

This confirms that the SMTP submission was successful, not necessarily that the message reached the recipient's inbox.

## U. Handling authentication errors

```python
except smtplib.SMTPAuthenticationError:
    print("Authentication failed. Check your Gmail credentials.")
```

Catches SMTP authentication errors.

This may occur when Gmail rejects the supplied credentials or App Password.

The application displays an understandable error message instead of exposing a technical traceback.

## V. Handling SMTP errors

```python
except smtplib.SMTPException as error:
    print(f"Email sending failed: {error}")
```

Catches other SMTP-related exceptions.

The `error` variable stores the exception information.

The f-string inserts the error details into the displayed message.

This helps identify problems that occur during SMTP communication or email submission.

## W. Handling operating-system errors

```python
except OSError as error:
    print(f"Connection or file error: {error}")
```

Catches operating-system-related errors raised inside the `try` block.

These can include network and connection failures.

The error message helps identify the problem.

Note: The template and logo are read before the SMTP `try` block, so file errors occurring during those earlier operations are not handled by this particular `except OSError` clause.

---

# 7. HTML Template Explanation

The HTML template is stored in:

`email_templates/template.html`

Its responsibility is to define the appearance and structure of the outgoing email.

## A. HTML document declaration

```html
<!DOCTYPE html>
<html lang="en">
```

`<!DOCTYPE html>` tells the browser or HTML parser that the document uses HTML5.

`<html lang="en">` defines the beginning of the HTML document and identifies English as its language.

## B. Document metadata

```html
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Automated Email</title>
</head>
```

`<head>` contains metadata about the HTML document.

`<meta charset="UTF-8">` specifies the character encoding.

`<meta name="viewport">` provides viewport information for different screen sizes.

`<title>` defines the document title.

## C. Email body

```html
<body style="
    margin: 0;
    padding: 20px;
    background-color: #f4f4f4;
    font-family: Arial, sans-serif;
">
```

The `<body>` element contains the visible email content.

Its inline CSS controls the background, spacing, and font.

Inline CSS is commonly used in email templates because email clients vary in their support for external stylesheets.

## D. Main email container

```html
<table
    role="presentation"
    width="100%"
    cellspacing="0"
    cellpadding="0"
    border="0"
>
```

Creates the outer email layout.

The table uses presentation semantics because it is being used for layout rather than displaying tabular data.

- `role="presentation"` identifies it as a layout table.
- `width="100%"` allows it to occupy the available width.
- `cellspacing="0"` removes spacing between cells.
- `cellpadding="0"` removes default cell padding.
- `border="0"` removes the default table border.

The template uses nested tables to create a more email-client-compatible layout.

## E. Company header

The header uses:

```html
<td style="
    background-color: #1e3a8a;
    padding: 25px;
    color: #ffffff;
    border-bottom: 5px solid #0f172a;
">
```

This defines the company header area.

The CSS properties control:

- Background color.
- Internal spacing.
- Text color.
- Bottom border.

## F. Company logo

```html
<img
    src="cid:company_logo"
    alt="{{company_name}} Logo"
    width="48"
    style="
        display: block;
        width: 48px;
        height: auto;
        border: 0;
        border-radius: 8px;
    "
>
```

Displays the company logo.

`src="cid:company_logo"` references the inline image embedded by Python.

`alt` provides alternative text if the image cannot be displayed.

`width="48"` defines the intended image width.

The inline CSS controls how the image is displayed.

## G. Company name and notification title

```html
<h1>
    {{company_name}}
</h1>
```

Displays the company name.

The placeholder is replaced by Python before the email is sent.

```html
<p>
    Automated Email Notification
</p>
```

Displays the notification subtitle.

## H. Email body section

```html
<h2>
    Hello, {{recipient_name}}!
</h2>

<p>
    {{message}}
</p>
```

Displays the recipient's name and the message entered by the user.

The placeholders are dynamically replaced by Python.

The email body also includes a closing statement and the sender's name.

## I. Email footer

The footer displays:

- Company name.
- Company phone number.
- Company email address.
- Copyright information.

These details are populated through the placeholders:

```html
{{company_name}}
{{phone}}
{{company_email}}
```

The footer uses a different background color and text styling to distinguish it from the main email body.

## J. Closing HTML elements

```html
</body>
</html>
```

These tags close the HTML body and the HTML document.

---

# 8. Environment Variables Configuration

The `.env` file contains the information required by the application.

Example:

```env
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_PASSWORD=your_gmail_app_password

SENDER_NAME=Wisdom
SENDER_PHONE=+234XXXXXXXXXX
COMPANY_NAME=Wisdom Python Automation Solutions
```

### Explanation

| Variable | Purpose |
|---|---|
| EMAIL_ADDRESS | Gmail account used to send emails. |
| EMAIL_PASSWORD | Gmail App Password used for authentication. |
| SENDER_NAME | Default sender name. |
| SENDER_PHONE | Default company phone number. |
| COMPANY_NAME | Default company name. |

The `.env` file must not be uploaded to a public Git repository.

Add the following entries to `.gitignore`:

```gitignore
.env
__pycache__/
*.pyc
```

---

# 9. Application Execution

To run Version 2:

1. Open the terminal inside the `version_2` directory.
2. Ensure the required Python dependencies are installed.
3. Ensure the `.env` file contains the required information.
4. Ensure `template.html` and `email_logo.png` exist in the correct directory.
5. Run the application.

Command:

```bash
python main.py
```

The application requests:

- Recipient email.
- Recipient name.
- Sender name.
- Company name.
- Company phone number.
- Email message.

For sender and company defaults, pressing Enter retains the corresponding value from `.env`, provided it exists.

The application then:

1. Loads the HTML template.
2. Replaces its placeholders.
3. Creates the email message.
4. Adds the plain-text alternative.
5. Adds the HTML alternative.
6. Embeds the company logo.
7. Connects to Gmail.
8. Authenticates.
9. Submits the email.

---

# 10. Security Considerations

Security is important when building an email automation application.

The following precautions are implemented:

**1. Environment variables**

Gmail credentials are stored outside the Python source code.

**2. Git protection**

The `.env` file is excluded from Git tracking through `.gitignore`.

**3. Gmail App Password**

The application uses a Gmail App Password instead of the account's normal Gmail password.

**4. TLS encryption**

The application establishes encrypted communication with Gmail using STARTTLS.

**5. HTML escaping**

User-provided information is passed through `html.escape()` before being inserted into the HTML template.

This reduces the risk of user-provided content being interpreted as HTML markup.

**6. Inline image embedding**

The logo is embedded directly in the email instead of relying on a public image URL.

---

# 11. Current Limitations

Version 2 provides a more professional email-sending experience, but it is not yet a complete email automation platform.

Current limitations include:

- No automatic email scheduling.
- No Google Sheets integration.
- No automated staff scheduling.
- No database integration.
- No user registration system.
- No bulk email management.
- No PDF report generation or attachment support.
- No graphical user interface.
- No email delivery tracking.
- No comprehensive email address validation.

Some of these capabilities will be introduced in subsequent versions.

---

# 12. Version Summary

Version 2 successfully upgrades the original email sender by introducing HTML templates, dynamic content replacement, company branding, and inline image embedding.

It also demonstrates the importance of separating application logic from presentation.

Python handles the email processing and delivery, while HTML handles the visual design.

This architecture provides a better foundation for building a larger and more flexible email automation system.

**Version: 2**

**Project: Python Email Automation System**

**Status: Implementation and testing completed before documentation.**
:::