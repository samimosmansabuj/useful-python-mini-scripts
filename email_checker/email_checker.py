import re
import dns.resolver
import smtplib
import socket

def is_valid_syntax(email):
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None

def has_mx_record(domain):
    try:
        records = dns.resolver.resolve(domain, 'MX')
        return [str(r.exchange) for r in records]
    except Exception:
        return []

def smtp_check(email):
    try:
        domain = email.split('@')[1]
        mx_records = has_mx_record(domain)
        if not mx_records:
            return False, "❌ No MX record found"

        mx_host = mx_records[0]
        server = smtplib.SMTP(timeout=10)
        server.connect(mx_host)
        server.helo(socket.gethostname())
        server.mail("check@example.com")
        code, message = server.rcpt(email)
        server.quit()

        return (code in (250, 251)), f"{code} {message.decode() if isinstance(message, bytes) else message}"

    except Exception as e:
        return False, f"Error: {e}"

def full_email_check(email):
    if not is_valid_syntax(email):
        return f"{email} => ❌ Invalid email format"

    domain = email.split('@')[1]
    mx_records = has_mx_record(domain)

    if not mx_records:
        return f"{email} => ❌ Domain not valid (no MX records)"

    valid, msg = smtp_check(email)
    if valid:
        return f"{email} => ✅ Email exists (SMTP verified)"
    else:
        return f"{email} => ⚠️ Domain valid, but SMTP check failed ({msg})"

while True:
    email = input("Enter Email: ")
    result = full_email_check(email)
    print(result)

