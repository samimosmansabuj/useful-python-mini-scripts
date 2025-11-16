import re
import dns.resolver
import smtplib
import socket

def smtp_check(email):
    domain = email.split('@')[1]
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        mx_host = str(mx_records[0].exchange)

        server = smtplib.SMTP(timeout=10)
        server.connect(mx_host)
        server.helo(socket.gethostname())
        server.mail('check@example.com')
        code, message = server.rcpt(email)
        server.quit()
        
        print("Code: ", code)
        print("message: ", message)

        return code == 250
    except Exception as e:
        return False

def full_email_check(email):
    if smtp_check(email):
        return "✅ Email exists (SMTP verified)"
    else:
        return "⚠️ Could not verify via SMTP (maybe blocked or doesn't exist)"

while True:
    email = input("Enter Email: ")
    result = full_email_check(email)
    print(f"{email} => {result}")

