from email.message import EmailMessage
import os
import smtplib


def build_digest_email(sender: str, recipient: str, subject: str, html_body: str) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content("View this report in an HTML-capable email client.")
    msg.add_alternative(html_body, subtype="html")
    return msg


def send_email_smtp(msg: EmailMessage) -> None:
    host = os.environ["SMTP_HOST"]
    port = int(os.environ.get("SMTP_PORT", "465"))
    user = os.environ["SMTP_USER"]
    password = os.environ["SMTP_PASS"]
    with smtplib.SMTP_SSL(host, port, timeout=10) as server:
        server.login(user, password)
        server.send_message(msg)


if __name__ == "__main__":
    email_msg = build_digest_email(
        "bot@example.com",
        "team@example.com",
        "PriceWatch Daily Digest",
        "<p>1 new deal found: <b>MECH-KB</b> at $79.00</p>",
    )
    print("Subject:", email_msg["Subject"], "| Parts:", len(email_msg.get_payload()))
