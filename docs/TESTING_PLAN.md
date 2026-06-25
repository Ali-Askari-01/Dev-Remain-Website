# Testing Strategy — Dev Remain

## 1. Scope Philosophy
This plan is intentionally realistic for a 2-person agency. It prioritizes shipping quality over heavyweight process. No end-to-end framework is required in v1.

## 2. Frontend Testing
### Manual Browser Matrix
- Chrome latest
- Firefox latest
- Safari latest
- Mobile Chrome on Android
- Mobile Safari on iPhone

### Accessibility Checklist
- Run axe DevTools on every public page before release.
- Tab through nav, buttons, and form fields.
- Confirm visible focus states.
- Confirm semantic headings and alt text.
- Confirm reduced-motion experience.

### Form Testing Cases
- Valid submission → success toast
- Invalid email → validation error
- Empty required fields → blocked submit
- Message shorter than 10 chars → blocked submit
- Message over 2000 chars → blocked submit
- Rapid repeat submissions → rate limiting path observed
- Honeypot manually filled → silent success, no visible break

### Animation Testing
- Test on a low-end device or DevTools CPU 4x slowdown.
- Test with `prefers-reduced-motion` enabled.
- Test mobile fallback where ScrollTrigger is disabled.

### Lighthouse Targets
- Performance > 90
- Accessibility > 95
- Best Practices > 90
- SEO = 100

## 3. Backend Testing
### `requirements-dev.txt`
```txt
pytest
httpx
pytest-cov
```

### Test File Structure
```text
backend/tests/
  test_contact.py
  test_portfolio.py
  conftest.py
```

### Contact Endpoint Tests
- Valid submission returns `200`
- Invalid email returns `422`
- Honeypot filled returns `200`
- 4th submission from same IP within hour returns `429`
- Missing required fields return `422`

### Portfolio Endpoint Tests
- Returns only published projects
- Category filter works
- Invalid slug returns `404`

### Example Pytest Shape
```py
def test_invalid_email_returns_422(client):
    payload = {
        'full_name': 'Test User',
        'email': 'bad-email',
        'service_interest': 'web_development',
        'message': 'Need a website for my company',
        'website': ''
    }
    response = client.post('/v1/contact', json=payload)
    assert response.status_code == 422
```

## 4. CI Rule
GitHub Actions must run `pytest` before any Railway deployment step. Failed tests block release.

## 5. Explicit v1 Decisions
- No Playwright/Cypress in v1.
- No visual regression suite in v1.
- Revisit E2E automation in v2 after public launch and stabilized pages.
