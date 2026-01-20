import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText

SMTP_EMAIL = "helloexamplehello42@gmail.com"
SMTP_PASSWORD = "vokestbrapbufhaj"

def send_report_email(to_email, pdf_path):

    # -------- STATIC FULL FEATURE SUMMARY ---------
    # If later you want dynamic values inserted, tell me — I’ll map them from your inference file.
    email_content = """
    <h2>Worker Safety Report</h2>

    <p>Hello,</p>
    <p>Please find below the summary of the safety assessment:</p>

    <h3>📌 Detection Summary</h3>
    <ul>
        <li><b>Safety Score:</b> Auto-calculated based on violation ratio</li>
        <li><b>Total Persons Detected:</b> Included in report</li>
        <li><b>Total Frames Processed:</b> Included in report</li>
        <li><b>Total Violations Detected:</b> Included in report</li>
    </ul>

    <h3>📌 PPE Detection Breakdown</h3>
    <ul>
        <li>✔ Hardhat Detection</li>
        <li>✔ No-Hardhat Detection</li>
        <li>✔ Safety Vest Detection</li>
        <li>✔ No-Vest Detection</li>
        <li>✔ Mask Detection</li>
        <li>✔ No-Mask Detection</li>
        <li>✔ Safety Gloves Detection</li>
        <li>✔ Shoe/PPE Footwear Detection</li>
        <li>✔ Worker Localization</li>
        <li>✔ Frame-wise Violation Tagging</li>
    </ul>

    <h3>📌 System Features</h3>
    <ul>
        <li>YOLOv8-based PPE classifier</li>
        <li>Automatic violation logging</li>
        <li>Safety score calculation</li>
        <li>PDF report generation</li>
        <li>Email automation (this email)</li>
    </ul>

    <p>The full PDF report is attached.</p>

    <p>Regards,<br>Safety Monitoring System</p>
    """

    # EMAIL SETUP
    msg = MIMEMultipart()
    msg["Subject"] = "Worker Safety Report"
    msg["From"] = SMTP_EMAIL
    msg["To"] = to_email

    # 👇 Attach HTML body instead of plain text
    msg.attach(MIMEText(email_content, "html"))

    # ATTACH PDF
    with open(pdf_path, "rb") as f:
        attachment = MIMEApplication(f.read(), _subtype="pdf")
        attachment.add_header("Content-Disposition", "attachment", filename="safety_report.pdf")
        msg.attach(attachment)

    # SEND EMAIL
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully.")
        return True

    except Exception as e:
        print("Email failed:", e)
        return False
