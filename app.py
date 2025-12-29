import smtplib
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

# Read environment variables
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT"))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# Email recipients
recipients = [
    "bhargavi84999@gmail.com",
    "sivaniguvvala@gmail.com",
    "devireddymeghana7@gmail.com",
    "balireddy27@gmail.com",
]

# Email message
message = """Subject: Python Tracking Notification

Hello,

This is a student of GITAMW.

Please do not reply to this email.

Regards,
Thallapureddy Bhargavi
"""

try:
    # Connect to SMTP server
    server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
    server.starttls()
    server.login(EMAIL_USER, EMAIL_PASSWORD)

    # Send emails
    for receiver in recipients:
        server.sendmail(EMAIL_USER, receiver, message)
        print(f"Email sent successfully to {receiver}")

    # Close connection AFTER sending all emails
    server.quit()

except Exception as e:
    print("Error occurred:", e)
