# Deployment & CI/CD Guide — Dev Remain

## 1. Frontend Deployment — Netlify
### Build Settings
- Build command: `npm run build`
- Publish directory: `dist`

### Domain and HTTPS
1. Connect GitHub repository to Netlify.
2. Set production branch to `main`.
3. Add custom domain `devremain.com` and `www.devremain.com`.
4. Update DNS at domain provider.
5. Let Netlify auto-enable HTTPS.

### Proxy File
`frontend/_redirects`
```txt
/api/*  https://api.devremain.com/:splat  200
/*      /404.html                         404
```

### Branch Strategy
- `main` → production
- `dev` → deploy preview or staging-like preview

## 2. Backend Deployment — Railway
### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Railway Env Vars
- `ENVIRONMENT=production`
- `DATABASE_URL=...`
- `RESEND_API_KEY=...`
- `RESEND_FROM_EMAIL=hello@devremain.com`
- `AGENCY_NOTIFICATION_EMAIL=hello@devremain.com`
- `CORS_ORIGINS=https://devremain.com,https://www.devremain.com`

### Health Check
- Path: `GET /v1/health`

### Migrations on Deploy
Run:
```bash
alembic upgrade head
```
Use either Railway pre-deploy command or release step script.

## 3. GitHub Actions — Frontend
`.github/workflows/frontend-deploy.yml`
```yaml
name: Frontend Deploy

on:
  push:
    branches: [main]
    paths:
      - 'frontend/**'
      - '.github/workflows/frontend-deploy.yml'

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: frontend
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'npm'
          cache-dependency-path: frontend/package-lock.json
      - run: npm ci
      - run: npm audit --audit-level=high || true
      - run: npm run build
      - run: npm install -g netlify-cli
      - run: netlify deploy --prod --dir=dist --site=$NETLIFY_SITE_ID --auth=$NETLIFY_AUTH_TOKEN
        env:
          NETLIFY_SITE_ID: ${{ secrets.NETLIFY_SITE_ID }}
          NETLIFY_AUTH_TOKEN: ${{ secrets.NETLIFY_AUTH_TOKEN }}
```

## 4. GitHub Actions — Backend
`.github/workflows/backend-deploy.yml`
```yaml
name: Backend Deploy

on:
  push:
    branches: [main]
    paths:
      - 'backend/**'
      - '.github/workflows/backend-deploy.yml'

jobs:
  test-and-deploy:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: backend
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt -r requirements-dev.txt
      - run: pip install pip-audit railway
      - run: pip-audit
      - run: pytest -q
      - run: railway up --service backend
        env:
          RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}
```

## 5. Rollback Procedure
### Netlify
- Use deploy history.
- Choose previous successful deploy.
- Click rollback.

### Railway
- Re-deploy previous known-good commit or rollback from deployment history in dashboard.

## 6. Release Checklist
- [ ] DNS connected
- [ ] SSL active
- [ ] DB migration applied
- [ ] Contact email tested
- [ ] Health check passing
- [ ] Lighthouse reviewed
