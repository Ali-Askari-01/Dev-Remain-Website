import re
from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, EmailStr, Field, field_validator

PHONE_RE = re.compile(r"^\+?[0-9\-\s()]{7,20}$")


class ContactInquiryIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: Optional[str] = Field(default=None, max_length=20)
    company: Optional[str] = Field(default=None, max_length=100)
    service_interest: Literal["mobile_app", "ai_automation", "web_development", "other"]
    message: str = Field(min_length=10, max_length=2000)
    website: Optional[str] = ""
    utm_source: Optional[str] = Field(default=None, max_length=100)
    utm_medium: Optional[str] = Field(default=None, max_length=100)
    utm_campaign: Optional[str] = Field(default=None, max_length=100)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v):
        if v and not PHONE_RE.match(v):
            raise ValueError("Invalid phone format")
        return v

    @field_validator("full_name", "message", "company")
    @classmethod
    def strip_whitespace(cls, v):
        return v.strip() if isinstance(v, str) else v


class ContactInquiryOut(BaseModel):
    success: bool
    message: str


class PortfolioListItem(BaseModel):
    id: str
    title: str
    slug: str
    short_description: str
    tech_stack: list[str]
    thumbnail_url: str | None = None
    live_url: str | None = None
    github_url: str | None = None
    category: str
    is_featured: bool
    sort_order: int
    published_at: datetime | None = None

    model_config = {"from_attributes": True}


class PortfolioDetail(PortfolioListItem):
    full_description: str


class HealthResponse(BaseModel):
    status: str
    timestamp: datetime
