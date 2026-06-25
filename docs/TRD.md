# TRD — Technical Requirements Document

## 1. Stack Specification
### Frontend
- Node.js: `20.19+` or `22.12+` for current Vite support.
- Vite: `^8.1.0`
- HTML5, CSS3, Vanilla JavaScript ES2022+
- GSAP: `^3.15.0`
- Lenis: `^1.3.23`
- Spline viewer: `@splinetool/viewer@^1.12.97` via jsDelivr/unpkg embed strategy

### Backend
- Python: `3.11+`
- FastAPI: `^0.138.1`
- Uvicorn: `^0.35.0`
- SQLAlchemy: `^2.0.51`
- Alembic: `^1.18.4`
- psycopg: `^3.2`
- Pydantic: `^2.11`
- pydantic-settings: `^2.10`
- slowapi: latest stable compatible release
- Resend Python SDK: `^2.x`

### Infrastructure
- Database: PostgreSQL 16+
- Frontend hosting: Netlify
- Backend hosting: Railway
- Version control: GitHub

## 2. Frontend Requirements
### Vite
- Use Vite as a bundler only, not a framework wrapper.
- Site runs in multi-page app mode with multiple HTML entry points.
- All scripts loaded as ES modules.
- GSAP must be installed via npm and imported from application code; do not use CDN `<script>` tags.
- Assets handled by Vite import pipeline for cache busting.

### Example `vite.config.js`
```js
import { defineConfig } from 'vite';
import { resolve } from 'node:path';

export default defineConfig({
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        services: resolve(__dirname, 'services.html'),
        portfolio: resolve(__dirname, 'portfolio.html'),
        about: resolve(__dirname, 'about.html'),
        contact: resolve(__dirname, 'contact.html'),
        privacy: resolve(__dirname, 'privacy-policy.html'),
        notFound: resolve(__dirname, '404.html')
      }
    }
  }
});
```

### GSAP Import Pattern
```js
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { SplitText } from 'gsap/SplitText';

gsap.registerPlugin(ScrollTrigger, SplitText);
```
Notes:
- Use npm package only.
- Tree shaking is improved when importing only required modules.
- SplitText is now included in the public GSAP package as of v3.13+.

### Lenis Initialization Pattern (Vanilla JS)
```js
import Lenis from 'lenis';

const lenis = new Lenis({
  duration: 1.05,
  smoothWheel: true,
  gestureOrientation: 'vertical'
});

function raf(time) {
  lenis.raf(time);
  requestAnimationFrame(raf);
}

requestAnimationFrame(raf);
```

### Spline Loading Requirement
- Prefer the official viewer package from jsDelivr/unpkg.
- Lazy load the Spline section with `IntersectionObserver` so the embed initializes only when near viewport.
- Keep total page weight under budget; only one hero Spline scene on homepage.

## 3. Browser Support Matrix
| Browser | Minimum |
|---|---:|
| Chrome | 90+ |
| Firefox | 88+ |
| Safari | 14+ |
| Edge | 90+ |
| Mobile Chrome | current-2 major |
| Mobile Safari | iOS 14+ |

## 4. Performance Budgets
- LCP: `< 2.5s`
- FID / INP target: `< 100ms` interaction responsiveness target for key actions
- CLS: `< 0.1`
- Total page weight: `< 2MB`, inclusive of critical assets and Spline embed cost
- Initial JS on homepage: target `< 220KB gzipped`
- Fonts: max 2 families, 4 files total

## 5. Accessibility Targets
- WCAG 2.1 AA target across all pages.
- Keyboard navigable menus and forms.
- Visible focus states using `:focus-visible`.
- Respect `prefers-reduced-motion`.
- Decorative cursor disabled on touch/coarse pointer devices.

## 6. Backend Requirements
- REST API under `/v1/`.
- Pydantic v2 validation for every input/output model.
- SQLAlchemy 2.0 typed ORM pattern.
- Alembic migrations required for schema changes.
- Async not required for v1; sync SQLAlchemy session is acceptable for small traffic.

## 7. API/CORS Requirements
- Production frontend domain only in production allowlist.
- Development may include `http://localhost:5173`.
- Never use wildcard CORS in production.

```py
allowed_origins = [
    'https://www.devremain.com',
    'https://devremain.com',
]

if settings.ENVIRONMENT == 'development':
    allowed_origins.append('http://localhost:5173')
```

## 8. Logging and Monitoring
- Log validation failures, rate limits, and email send failures.
- Keep personally sensitive logs minimal.
- Add Railway health check endpoint.

## 9. Quality Gates
- `npm run build` must pass.
- `pytest` must pass.
- `pip-audit` and `npm audit` reviewed before deploy.
- Lighthouse CI for homepage and contact page.
