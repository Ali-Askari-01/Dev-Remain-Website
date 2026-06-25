import logging

import resend

from config import settings
from models.db_models import Inquiry

logger = logging.getLogger(__name__)


def _send_email(to: str, subject: str, html: str) -> bool:
    if not settings.RESEND_API_KEY or settings.RESEND_API_KEY.startswith("re_xxx"):
        logger.warning("Resend API key not configured — skipping email to %s", to)
        return False

    resend.api_key = settings.RESEND_API_KEY
    try:
        resend.Emails.send({
            "from": settings.RESEND_FROM_EMAIL,
            "to": [to],
            "subject": subject,
            "html": html,
        })
        return True
    except Exception:
        logger.exception("Failed to send email to %s", to)
        return False


def send_internal_email(inquiry: Inquiry) -> bool:
    subject = f"New Dev Remain Inquiry — {inquiry.service_interest.value} from {inquiry.full_name}"
    html = f"""
    <h2>New inquiry on devremain.com</h2>
    <p><strong>Name:</strong> {inquiry.full_name}</p>
    <p><strong>Email:</strong> {inquiry.email}</p>
    <p><strong>Phone:</strong> {inquiry.phone or 'N/A'}</p>
    <p><strong>Company:</strong> {inquiry.company or 'N/A'}</p>
    <p><strong>Service:</strong> {inquiry.service_interest.value}</p>
    <p><strong>UTM Source:</strong> {inquiry.utm_source or 'N/A'}</p>
    <p><strong>UTM Medium:</strong> {inquiry.utm_medium or 'N/A'}</p>
    <p><strong>UTM Campaign:</strong> {inquiry.utm_campaign or 'N/A'}</p>
    <p><strong>Message:</strong></p>
    <p>{inquiry.message}</p>
    """
    return _send_email(settings.AGENCY_NOTIFICATION_EMAIL, subject, html)


def send_confirmation_email(inquiry: Inquiry) -> bool:
    subject = "We received your message — Dev Remain"
    html = f"""
    <p>Hi {inquiry.full_name},</p>
    <p>Thanks for reaching out to Dev Remain. We've received your message and will get back to you within 24 hours.</p>
    <p>If your project is urgent, you can also reply to this email or contact us on WhatsApp.</p>
    <p>Best,<br>Dev Remain<br>Karachi, Pakistan</p>
    """
    return _send_email(inquiry.email, subject, html)
