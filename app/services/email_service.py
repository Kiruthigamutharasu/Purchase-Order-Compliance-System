import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

# Load email credentials from environment variables
EMAIL = os.getenv("EMAIL_USER")
PASSWORD = os.getenv("EMAIL_PASSWORD")

def send_email(result: dict, to_email: str):
    """
    Send HTML email notification with validation result.
    """
    subject = f"Purchase Order Validation Result: {result['status']}"

    if result["issues"]:
        issues_li = "".join([f"<li>{issue}</li>" for issue in result["issues"]])
        issues_html = f"<ul>{issues_li}</ul>"
    else:
        issues_html = "<p>No issues found. Your document is fully compliant.</p>"

    color = "green" if result["status"] == "Approved" else "red"

    html_content = f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #333;">
        <h2 style="color: #2E86C1;">Purchase Order Validation Result</h2>
        <p>Dear User,</p>
        <p>Your recent upload has been processed. The status of your Purchase Order is:</p>
        <h3 style="color: {color};">{result['status']}</h3>
        <h4>Issues / Observations:</h4>
        {issues_html}
        <br>
        <p>If your document was rejected, please correct the highlighted issues and submit again.</p>
        <hr>
        <p style="font-size: 0.9em; color: #7F8C8D;">Best Regards,<br><strong>Compliance Team</strong></p>
      </body>
    </html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = to_email

    msg.attach(MIMEText(html_content, "html"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL, PASSWORD)
            server.send_message(msg)
    except Exception as e:
        print("Email failed:", e)