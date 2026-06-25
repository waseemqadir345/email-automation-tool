# Email Automation Tool

Send 500+ personalized emails from an Excel/CSV contact list automatically.

## Features
- Personalized emails using placeholders ({name}, {company}, etc.)
- HTML email support with professional formatting
- File attachments (PDF, images, etc.)
- Smart rate limiting to avoid spam blocks
- Detailed success/failure logging

## Tech Stack
Python, Pandas, smtplib (SMTP)

## Usage
1. pip install pandas openpyxl
2. Set your Gmail App Password in the config
3. python email_automation_tool.py sample  (creates sample Excel)
4. python email_automation_tool.py         (sends emails)
pip install -r requirements.txt

Copy to clipboard
Insert at cursor

## 🚀 Usage
1. Set your Gmail App Password in the config section of the script
2. Create a sample contacts file:

   python email_automation_tool.py sample

Copy to clipboard
Insert at cursor
3. Fill in your contacts in `contacts.xlsx`
4. Send the emails:

   python email_automation_tool.py

Copy to clipboard
Insert at cursor

## 📋 Excel Format
| name | email | company | custom_message |
|------|-------|---------|----------------|
| John Smith | john@example.com | Acme Inc | Your personal message here |

## 👨‍💻 Author
**M Waseem Q** — Python Developer & Automation Specialist
