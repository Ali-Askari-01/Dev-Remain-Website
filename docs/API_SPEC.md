# FastAPI REST API Specification — Dev Remain

## 1. Base URL
- Public path: `/v1/`
- Via frontend proxy in production: `/api/v1/...`

## 2. Endpoint Summary
- `POST /v1/contact`
- `GET /v1/portfolio`
- `GET /v1/portfolio/{slug}`
- `GET /v1/health`

## 3. Pydantic Models
```py
from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, EmailStr, Field, field_validator
import re

PHONE_RE = re.compile(r'^\+?[0-9\-\s()]{7,20}$')

class ContactInquiryIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: Optional[str] = Field(default=None, max_length=20)
    company: Optional[str] = Field(default=None, max_length=100)
    service_interest: Literal['mobile_app', 'ai_automation', 'web_development', 'other']
    message: str = Field(min_length=10, max_length=2000)
    website: Optional[str] = ''  # honeypot
    utm_source: Optional[str] = Field(default=None, max_length=100)
    utm_medium: Optional[str] = Field(default=None, max_length=100)
    utm_campaign: Optional[str] = Field(default=None, max_length=100)

    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v):
        if v and not PHONE_RE.match(v):
            raise ValueError('Invalid phone format')
        return v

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

class PortfolioDetail(PortfolioListItem):
    full_description: str

class HealthResponse(BaseModel):
    status: str
    timestamp: datetime
```

## 4. `POST /v1/contact`
### Behavior
- Validate payload.
- If honeypot `website` is filled, silently return `200` success but do not create business workflow.
- Enforce rate limit: max `3` submissions per IP per hour at business logic layer, plus burst limit at middleware.
- Store inquiry.
- Send internal notification and client confirmation email.

### Success Response
```json
{
  "success": true,
  "message": "We'll get back to you within 24 hours"
}
```

### Error Codes
- `422` validation error
- `429` rate limited
- `500` server error

### Example Router
```py
from fastapi import APIRouter, Depends, Request, HTTPException

router = APIRouter(prefix='/v1', tags=['contact'])

@router.post('/contact', response_model=ContactInquiryOut)
def create_contact(payload: ContactInquiryIn, request: Request, db=Depends(get_db)):
    if payload.website:
        return ContactInquiryOut(success=True, message="We'll get back to you within 24 hours")

    ip = request.client.host if request.client else None
    if is_rate_limited(db, ip):
        raise HTTPException(status_code=429, detail='Too many submissions. Please try again later.')

    inquiry = save_inquiry(db, payload, ip)
    send_internal_email(inquiry)
    send_confirmation_email(inquiry)
    return ContactInquiryOut(success=True, message="We'll get back to you within 24 hours")
```

## 5. `GET /v1/portfolio`
### Query Params
- `category` optional

### Behavior
- Return only records with `published_at IS NOT NULL`.
- Order by `sort_order ASC`, then `published_at DESC`.

## 6. `GET /v1/portfolio/{slug}`
- Return a single published project.
- `404` if slug missing or draft.

## 7. `GET /v1/health`
```json
{
  "status": "ok",
  "timestamp": "2026-06-25T17:30:00Z"
}
```

## 8. Router File Structure
```text
backend/
  routers/
    contact.py
    portfolio.py
    health.py
```

## 9. CORS Middleware
```py
from fastapi.middleware.cors import CORSMiddleware

allowed_origins = ['https://www.devremain.com', 'https://devremain.com']
if settings.ENVIRONMENT == 'development':
    allowed_origins.append('http://localhost:5173')

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=['GET', 'POST', 'OPTIONS'],
    allow_headers=['*'],
)
```
