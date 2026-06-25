# System Architecture — Dev Remain

## 1. Overview
Dev Remain uses a simple two-service architecture optimized for speed, maintainability, and low operational overhead.

1. **Static frontend** on Netlify
2. **FastAPI backend** on Railway backed by PostgreSQL

The public site remains static for maximum performance. Dynamic behavior is limited to API requests for contact submission and portfolio data.

## 2. High-Level Topology
```text
User Browser
   |
   | HTTPS
   v
Netlify (frontend: HTML/CSS/JS)
   |  rewrite/proxy for /api/*
   v
Railway (FastAPI)
   |
   +--> PostgreSQL
   |
   +--> Resend Email API
```

Frontend code should call `https://www.devremain.com/api/v1/...` in production. Netlify proxies `/api/*` to `https://api.devremain.com/*` or directly to the Railway service URL.

## 3. Service Responsibilities
### Frontend Service
- Render public pages.
- Load animations and Spline only when needed.
- Validate forms client-side.
- Send REST calls to `/api/v1/contact` and portfolio endpoints.

### Backend Service
- Accept and validate requests.
- Enforce rate limits and honeypot checks.
- Persist inquiries and portfolio records.
- Send internal and confirmation emails.

## 4. Request Lifecycle — Contact Submission
```text
1. User fills contact form
2. Frontend JS validates fields and honeypot remains empty
3. Frontend POSTs /api/v1/contact
4. Netlify proxy rewrites /api/* to Railway backend
5. FastAPI validates payload with Pydantic
6. Rate limiter checks IP and honeypot
7. SQLAlchemy inserts inquiry into PostgreSQL
8. Email service sends:
   - internal notification to Dev Remain
   - confirmation email to client
9. FastAPI returns JSON success response
10. Frontend shows success toast / GSAP reveal
```

## 5. Environment Strategy
### Local Development
- `frontend/.env`
- `backend/.env`
- Frontend `VITE_API_URL=http://localhost:8000`
- Backend `DATABASE_URL=postgresql+psycopg://...`

### Production
- Netlify stores public env values only.
- Railway stores server secrets and connection strings.
- Resend API key exists only on Railway.

## 6. Folder Structure
```text
frontend/
  index.html
  services.html
  portfolio.html
  about.html
  contact.html
  privacy-policy.html
  404.html
  src/
    css/
    js/
    assets/
backend/
  main.py
  config.py
  database.py
  routers/
  models/
  services/
  middleware/
  alembic/
```

## 7. Netlify Proxy Configuration
### `_redirects`
```txt
/api/*  https://api.devremain.com/:splat  200
```

Benefits:
- Cleaner frontend API path.
- Easier domain switching later.
- Fewer visible backend implementation details.
- Reduced need for permissive CORS if all production requests flow through same origin.

## 8. Deployment Domains
- `https://www.devremain.com` → Netlify frontend
- `https://api.devremain.com` → Railway backend via custom domain

## 9. Data Flow Decisions
- Portfolio pages can be statically authored for flagship work.
- Portfolio list can still consume API for easier future growth.
- Contact writes are always server-mediated; no direct third-party email call from frontend.

## 10. Failure Modes
- If Resend fails after DB insert, return success only if inquiry was stored and queue/manual retry is logged.
- If DB fails, return 500 and show user retry message.
- If Railway is unavailable, frontend should show graceful error and WhatsApp fallback CTA.

## 11. Scaling Notes
- Architecture is intentionally small for v1.
- Future add-ons: admin dashboard, CMS, CRM sync, analytics events pipeline.
