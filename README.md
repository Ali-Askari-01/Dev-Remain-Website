# Dev Remain — Agency Website

Premium lead-generation website for Dev Remain, a Karachi-based tech agency building mobile apps, AI automations, and web platforms.

## Stack

- **Frontend:** Vite 8 MPA, vanilla HTML/CSS/JS, GSAP, Lenis
- **Backend:** FastAPI, SQLAlchemy, Alembic
- **Database:** Supabase (PostgreSQL)
- **Email:** Resend
- **Hosting:** Netlify (frontend) + Railway (backend)

## Quick Start

### Prerequisites

- Node.js 22+
- Python 3.11+
- Supabase project with connection string
- Resend API key (for contact emails)

### Frontend

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

Opens at `http://localhost:5173`

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env          # Add your Supabase DATABASE_URL
alembic upgrade head
uvicorn main:app --reload
```

API at `http://localhost:8000` — docs at `/docs`

### Database Migrations

```bash
cd backend
alembic upgrade head
```

Seed portfolio data (optional):

```bash
# Run infra/supabase/seed.sql in Supabase SQL Editor
```

## Project Structure

```
dev-remain/
├── docs/           # Planning specifications
├── frontend/       # Vite multi-page app
├── backend/        # FastAPI service
├── infra/          # Docker, seed data, deployment configs
└── .github/        # CI/CD workflows
```

## Documentation

All planning docs live in [`docs/`](docs/). Start with [PRD.md](docs/PRD.md) and [FOLDER_STRUCTURE.md](docs/FOLDER_STRUCTURE.md).

## Deploy

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for Netlify + Railway setup.
