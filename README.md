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
