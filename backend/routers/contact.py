from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from database import get_db
from middleware.rate_limit import limiter
from models.db_models import Inquiry, InquiryStatus, ServiceInterest
from models.schemas import ContactInquiryIn, ContactInquiryOut
from services.email_service import send_confirmation_email, send_internal_email
from services.rate_limiter import is_rate_limited, record_submission

router = APIRouter(prefix="/v1", tags=["contact"])

SUCCESS_MSG = "We'll get back to you within 24 hours"


@router.post("/contact", response_model=ContactInquiryOut)
@limiter.limit("5/minute")
def create_contact(request: Request, payload: ContactInquiryIn, db: Session = Depends(get_db)):
    if payload.website:
        return ContactInquiryOut(success=True, message=SUCCESS_MSG)

    ip = request.client.host if request.client else None

    if is_rate_limited(db, ip):
        raise HTTPException(status_code=429, detail="Too many submissions. Please try again later.")

    inquiry = Inquiry(
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        company=payload.company,
        service_interest=ServiceInterest(payload.service_interest),
        message=payload.message,
        status=InquiryStatus.new,
        ip_address=ip,
        honeypot_triggered=False,
        utm_source=payload.utm_source,
        utm_medium=payload.utm_medium,
        utm_campaign=payload.utm_campaign,
    )

    try:
        db.add(inquiry)
        db.commit()
        db.refresh(inquiry)
        record_submission(db, ip)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to save inquiry. Please try again.")

    send_internal_email(inquiry)
    send_confirmation_email(inquiry)

    return ContactInquiryOut(success=True, message=SUCCESS_MSG)
