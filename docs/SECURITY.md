# Security Implementation Plan — Dev Remain

## 1. Threat Model Summary
Main risks for v1 are spam form submissions, API abuse, exposed API keys, weak CORS, accidental secret commits, and avoidable dependency issues. Dev Remain does not have user auth in v1, so the focus is securing public input surfaces and deployment hygiene.

## 2. Input Validation
### Backend — Pydantic v2
- Validate all incoming API payloads with field constraints and validators.
- Reject invalid email, malformed phone, short/overlong messages, and invalid enum values.
- Normalize whitespace before DB insert.

### Frontend — Pure JS Validation
```js
const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const phoneRe = /^\+?[0-9\-\s()]{7,20}$/;

function validateContactForm(data) {
  const errors = {};
  if (!data.full_name || data.full_name.trim().length < 2) errors.full_name = 'Enter your name';
  if (!emailRe.test(data.email)) errors.email = 'Enter a valid email';
  if (data.phone && !phoneRe.test(data.phone)) errors.phone = 'Enter a valid phone number';
  if (!data.message || data.message.trim().length < 10 || data.message.length > 2000) errors.message = 'Message must be 10–2000 characters';
  return errors;
}
```

## 3. Rate Limiting
### Layer 1 — `slowapi`
- Apply `5 req/minute` on contact route per IP.

### Layer 2 — DB-backed sustained protection
- Check `contact_rate_limits` table.
- Max `3` successful submissions per hour per IP.
- This blocks slower repeated abuse that might evade burst-only rules.

## 4. Honeypot CAPTCHA
- Hidden field: `name="website"`.
- Keep visually hidden, not `display:none` for basic bot detection.
- JS sets it to empty on load.
- API returns success response but silently discards or flags the submission.

## 5. CORS
- Explicitly allow only:
  - `https://www.devremain.com`
  - `https://devremain.com`
  - `http://localhost:5173` in development only
- Never use `allow_origins=["*"]` in production.

## 6. Netlify Security Headers
### `_headers`
```txt
/*
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'self'; script-src 'self' https://cdn.jsdelivr.net https://unpkg.com; style-src 'self' 'unsafe-inline' https://api.fontshare.com https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com https://api.fontshare.com data:; img-src 'self' data: https:; connect-src 'self' https://www.devremain.com https://api.devremain.com; frame-src https://my.spline.design https://prod.spline.design; object-src 'none'; base-uri 'self'; form-action 'self';
```

## 7. Environment Variable Policy
- Never commit `.env`.
- Add `.env*` to `.gitignore` except `.env.example`.

### `frontend/.env.example`
```env
VITE_API_URL=http://localhost:8000
VITE_WHATSAPP_NUMBER=923001234567
```

### `backend/.env.example`
```env
ENVIRONMENT=development
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/devremain
RESEND_API_KEY=re_xxxxxxxxx
RESEND_FROM_EMAIL=hello@devremain.com
AGENCY_NOTIFICATION_EMAIL=hello@devremain.com
CORS_ORIGINS=http://localhost:5173,https://devremain.com,https://www.devremain.com
```

## 8. SQL Injection Prevention
- Use SQLAlchemy ORM for all reads/writes.
- If raw SQL is ever required, use parameterized queries only.
- Never concatenate input into SQL strings.

## 9. API Key Protection
- Resend key stays server-side only.
- Frontend never calls Resend directly.
- Rotate keys if exposed in logs or screenshots.

## 10. Dependency Security
Add these checks to CI:
```bash
npm audit --audit-level=high
pip-audit
```

## 11. DDoS / Abuse Protection
- Put Cloudflare free tier in front of the public domains.
- Benefits: DNS, caching, rate limiting, bot filtering, and basic DDoS mitigation.
- Especially useful for Pakistan-origin traffic variability and common low-cost bot abuse.

## 12. Operational Rules
- Use separate dev and prod env vars.
- Remove verbose traceback exposure in production.
- Log suspicious repeated submissions with IP and timestamp.
