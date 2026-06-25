from pydantic import ValidationError
import pytest

from models.schemas import ContactInquiryIn


def test_valid_contact_payload():
    payload = ContactInquiryIn(
        full_name="John Doe",
        email="john@example.com",
        service_interest="mobile_app",
        message="I need a mobile app built for my business.",
    )
    assert payload.full_name == "John Doe"


def test_invalid_phone():
    with pytest.raises(ValidationError):
        ContactInquiryIn(
            full_name="John Doe",
            email="john@example.com",
            phone="abc",
            service_interest="mobile_app",
            message="I need a mobile app built for my business.",
        )
