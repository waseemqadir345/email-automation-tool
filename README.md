# Email Automation Tool

Send 500+ personalized emails automatically from an Excel/CSV contact list.
Each email is customized with the recipient's name, company, and a personal message.

## ✨ Features
- 📊 Reads contacts from Excel or CSV files
- ✉️ Personalized emails using placeholders ({name}, {company}, etc.)
- 🎨 Professional HTML email formatting
- 📎 File attachments (PDF, images, etc.)
- 🚀 Smart rate limiting to avoid spam blocks
- 📝 Detailed success/failure logging

## 🛠️ Tech Stack
Python · Pandas · smtplib (SMTP)

## 📦 Installation

pip install -r requirements.txt

## 🚀 Usage
1. Set your Gmail App Password in the config section of the script
2. Create a sample contacts file:

python email_automation_tool.py sample

3. Fill in your contacts in `contacts.xlsx`
4. Send the emails:

python email_automation_tool.py


## 📋 Excel Format
| name | email | company | custom_message |
|------|-------|---------|----------------|
| John Smith | john@example.com | Acme Inc | Your personal message here |

## 👨‍💻 Author
**M Waseem Q** — Python Developer & Automation Specialist
