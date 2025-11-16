import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from dotenv import load_dotenv
import os

load_dotenv()

USER_EMAIL = os.getenv("USER_EMAIL")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")
receiver_email = "samim.o.sabuj01@gmail.com"

msg = MIMEMultipart()
msg["From"] = USER_EMAIL
msg["To"] = receiver_email
msg['Subject'] = "Test Email with Attachment"

# Email Body
body = "Hello, This is n automated email with attachment using Python!"
msg.attach(MIMEText(body, "plain"))

# Add Attachments
attachment_file = "medical_report_.pdf"
with open(attachment_file, "rb") as attachment:
    part = MIMEBase("application", "octet-stream")
    part.set_payload(attachment.read())
    encoders.encode_base64(part)
    part.add_header("Content-Disposition", f"attachment; filename={attachment_file}")
    msg.attach(part)


#Connect to Email SMTP Sever
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(USER_EMAIL, EMAIL_APP_PASSWORD)
server.send_message(msg)
server.quit()

print("Email Sent Seccessfully!")




