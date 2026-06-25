# Complete Project Structure — Dev Remain

```text
devremain/
├── frontend/                            # Vite static multi-page frontend
│   ├── index.html                       # Homepage entry point
│   ├── services.html                    # Services overview page
│   ├── portfolio.html                   # Portfolio listing page
│   ├── about.html                       # Founder story and credibility page
│   ├── contact.html                     # Contact form + WhatsApp CTA
│   ├── privacy-policy.html              # Privacy page for compliance/trust
│   ├── 404.html                         # Custom not-found page
│   ├── vite.config.js                   # Vite MPA build config
│   ├── package.json                     # Frontend dependencies and scripts
│   ├── .env                             # Local-only VITE_API_URL etc.
│   ├── .env.example                     # Safe public example env file
│   ├── _headers                         # Netlify security headers
│   ├── _redirects                       # Netlify proxy rules for /api/*
│   ├── public/                          # Static passthrough assets if needed
│   └── src/
│       ├── css/
│       │   ├── root.css                 # Global tokens and custom properties
│       │   ├── reset.css                # Modern CSS reset and base rules
│       │   ├── typography.css           # Headings, body copy, links
│       │   ├── components.css           # Shared component classes
│       │   ├── animations.css           # CSS keyframes and reveal classes
│       │   └── pages/                   # Page-specific stylesheets
│       ├── js/
│       │   ├── main.js                  # Global bootstrapping
│       │   ├── animations/
│       │   │   ├── loader.js            # Loader and hero entry sequence
│       │   │   ├── hero.js              # Hero timeline and Spline logic
│       │   │   ├── scroll.js            # ScrollTrigger registration
│       │   │   └── reveal.js            # IntersectionObserver fallback
│       │   ├── components/
│       │   │   ├── cursor.js            # Custom cursor class
│       │   │   ├── nav.js               # Nav menu and sticky state
│       │   │   ├── form.js              # Contact form validation + submit
│       │   │   └── cards.js             # Glow and portfolio hover logic
│       │   ├── pages/                   # Page-level entry modules
│       │   └── utils/                   # Helpers such as toast, media queries
│       └── assets/
│           ├── fonts/                   # Self-hosted or downloaded fonts
│           ├── images/                  # WebP images and OG graphics
│           └── icons/                   # SVG icons and favicon assets
├── backend/                             # FastAPI service
│   ├── main.py                          # FastAPI app bootstrap
│   ├── config.py                        # Settings via pydantic-settings
│   ├── database.py                      # Engine, sessionmaker, DB deps
│   ├── requirements.txt                 # Production Python deps
│   ├── requirements-dev.txt             # Pytest, httpx, pip-audit, etc.
│   ├── Dockerfile                       # Railway container build
│   ├── .env                             # Local-only secrets
│   ├── .env.example                     # Safe backend env template
│   ├── routers/
│   │   ├── contact.py                   # POST /v1/contact
│   │   ├── portfolio.py                 # Portfolio list/detail endpoints
│   │   └── health.py                    # Railway health endpoint
│   ├── models/
│   │   ├── db_models.py                 # SQLAlchemy ORM tables
│   │   └── schemas.py                   # Pydantic request/response models
│   ├── services/
│   │   ├── email_service.py             # Resend integration
│   │   └── rate_limiter.py              # DB fallback rate limiting logic
│   ├── middleware/
│   │   └── cors.py                      # Central CORS configuration
│   └── alembic/
│       ├── env.py                       # Alembic environment config
│       ├── script.py.mako               # Migration template
│       └── versions/                    # Individual migration files
└── .github/
    └── workflows/
        ├── frontend-deploy.yml          # Frontend CI/CD to Netlify
        └── backend-deploy.yml           # Backend CI/CD and security checks
```

## Notes
- Keep generated build output (`dist/`) out of Git.
- Store portfolio screenshots in `frontend/src/assets/images/portfolio/`.
- If static case-study pages grow, create `frontend/portfolio/` subfolder for HTML entries.
