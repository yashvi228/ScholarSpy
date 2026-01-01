import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List
from app.config import settings
import logging

logger = logging.getLogger(__name__)


class EmailService:
    """Service for sending email notifications"""
    
    async def send_deadline_alert(
        self, recipient_email: str, scholarship_title: str, deadline: str
    ):
        """Send deadline alert email"""
        if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
            logger.warning("SMTP credentials not configured, skipping email")
            return
        
        message = MIMEMultipart("alternative")
        message["Subject"] = f"Scholarship Deadline Alert: {scholarship_title}"
        message["From"] = settings.SMTP_USER
        message["To"] = recipient_email
        
        # Create email body
        text = f"""
        Dear User,
        
        This is a reminder that the scholarship "{scholarship_title}" has a deadline approaching.
        
        Deadline: {deadline}
        
        Don't miss out on this opportunity!
        
        Best regards,
        ScholarLens Team
        """
        
        html = f"""
        <html>
          <body>
            <h2>Scholarship Deadline Alert</h2>
            <p>Dear User,</p>
            <p>This is a reminder that the scholarship <strong>{scholarship_title}</strong> has a deadline approaching.</p>
            <p><strong>Deadline:</strong> {deadline}</p>
            <p>Don't miss out on this opportunity!</p>
            <p>Best regards,<br>ScholarLens Team</p>
          </body>
        </html>
        """
        
        part1 = MIMEText(text, "plain")
        part2 = MIMEText(html, "html")
        
        message.attach(part1)
        message.attach(part2)
        
        try:
            await aiosmtplib.send(
                message,
                hostname=settings.SMTP_HOST,
                port=settings.SMTP_PORT,
                username=settings.SMTP_USER,
                password=settings.SMTP_PASSWORD,
                use_tls=True
            )
            logger.info(f"Deadline alert sent to {recipient_email}")
        except Exception as e:
            logger.error(f"Error sending email to {recipient_email}: {str(e)}")
    
    async def send_bulk_alerts(
        self, recipients: List[str], scholarship_title: str, deadline: str
    ):
        """Send deadline alerts to multiple recipients"""
        for recipient in recipients:
            await self.send_deadline_alert(recipient, scholarship_title, deadline)

