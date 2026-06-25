"""
Email Automation Tool
Send personalized bulk emails from an Excel/CSV contact list.
Supports: HTML emails, attachments, placeholders ({name}, {company}, etc.),
rate limiting, and detailed success/failure logging.
"""

import smtplib
import ssl
import time
import logging
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pathlib import Path

import pandas as pd


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465                      # SSL port
SENDER_EMAIL = "youremail@gmail.com"
SENDER_PASSWORD = "your-app-password"  # Gmail App Password (NOT your normal password)
SENDER_NAME = "M Waseem Q"

# Email content (use {column_name} placeholders from your Excel file)
EMAIL_SUBJECT = "Quick question, {name}"
EMAIL_BODY_HTML = """
<html>
  <body style="font-family: Arial, sans-serif; color: #333; line-height:1.6;">
    <p>Hi {name},</p>
    <p>I came across <b>{company}</b> and wanted to reach out personally.</p>
    <p>{custom_message}</p>
    <p>Best regards,<br>
    M Waseem Q<br>
    Python Developer &amp; Automation Specialist</p>
  </body>
</html>
"""

CONTACTS_FILE = "contacts.xlsx"      # Your Excel/CSV file
ATTACHMENT_FILE = None               # e.g. "brochure.pdf" or None
DELAY_BETWEEN_EMAILS = 3             # seconds (avoid spam blocks)
BATCH_SIZE = 50                      # pause after every N emails
BATCH_PAUSE = 60                     # seconds pause between batches

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("email_log.txt"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Core functions
# ---------------------------------------------------------------------------
def load_contacts(file_path):
    """Read contacts from an Excel or CSV file into a DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Contacts file not found: {file_path}")

    if path.suffix.lower() in (".xlsx", ".xls"):
        df = pd.read_excel(path)
    elif path.suffix.lower() == ".csv":
        df = pd.read_csv(path)
    else:
        raise ValueError("Use a .xlsx, .xls or .csv file.")

    df.columns = [c.strip().lower() for c in df.columns]
    if "email" not in df.columns:
        raise ValueError("Your file must have an 'email' column.")

    df = df.dropna(subset=["email"])
    log.info("Loaded %d contacts from %s", len(df), file_path)
    return df


def build_message(row):
    """Create a personalized MIME email for a single contact."""
    data = row.to_dict()

    # Safely fill placeholders; missing fields become empty strings
    def fill(template):
        class _Safe(dict):
            def __missing__(self, key):
                return ""
        return template.format_map(_Safe(data))

    msg = MIMEMultipart()
    msg["From"] = f"{SENDER_NAME} <{SENDER_EMAIL}>"
    msg["To"] = data["email"]
    msg["Subject"] = fill(EMAIL_SUBJECT)

    msg.attach(MIMEText(fill(EMAIL_BODY_HTML), "html"))

    if ATTACHMENT_FILE:
        attach_path = Path(ATTACHMENT_FILE)
        if attach_path.exists():
            with open(attach_path, "rb") as f:
                part = MIMEApplication(f.read(), Name=attach_path.name)
            part["Content-Disposition"] = f'attachment; filename="{attach_path.name}"'
            msg.attach(part)
        else:
            log.warning("Attachment not found: %s", ATTACHMENT_FILE)

    return msg


def send_bulk_emails():
    """Main routine: load contacts and send personalized emails."""
    contacts = load_contacts(CONTACTS_FILE)

    sent, failed = 0, 0
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        log.info("Logged in as %s. Starting to send...", SENDER_EMAIL)

        for index, row in contacts.iterrows():
            recipient = row["email"]
            try:
                message = build_message(row)
                server.sendmail(SENDER_EMAIL, recipient, message.as_string())
                sent += 1
                log.info("[%d] Sent to %s", index + 1, recipient)
            except Exception as exc:
                failed += 1
                log.error("[%d] FAILED %s -> %s", index + 1, recipient, exc)

            # Rate limiting
            time.sleep(DELAY_BETWEEN_EMAILS)
            if (index + 1) % BATCH_SIZE == 0:
                log.info("Sent %d. Pausing %ds...", index + 1, BATCH_PAUSE)
                time.sleep(BATCH_PAUSE)

    log.info("DONE. Sent: %d | Failed: %d", sent, failed)


def create_sample_contacts(file_path="contacts.xlsx"):
    """Generate a sample Excel file so users know the required format."""
    sample = pd.DataFrame({
        "name": ["John Smith", "Sarah Lee", "Ahmed Khan"],
        "email": ["john@example.com", "sarah@example.com", "ahmed@example.com"],
        "company": ["Acme Inc", "BrightTech", "Khan Traders"],
        "custom_message": [
            "I help businesses automate their email outreach.",
            "I noticed you might benefit from workflow automation.",
            "I'd love to help streamline your operations.",
        ],
    })
    sample.to_excel(file_path, index=False)
    log.info("Sample contacts file created: %s", file_path)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "sample":
        create_sample_contacts()
    else:
        send_bulk_emails()
