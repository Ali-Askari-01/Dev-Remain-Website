# Dev Remain Launch Checklist

Use this checklist before going live. See [PRD.md](../docs/PRD.md) for full context.

## Pre-Launch

- [ ] Supabase project created and `DATABASE_URL` set in Railway
- [ ] `alembic upgrade head` run against Supabase
- [ ] `infra/supabase/seed.sql` run in Supabase SQL Editor
- [ ] Resend API key configured and domain verified
- [ ] `VITE_WHATSAPP_NUMBER` set to real number
- [ ] Netlify site connected to GitHub repo
- [ ] Railway backend deployed with health check passing
- [ ] Custom domains configured (devremain.com, api.devremain.com)
- [ ] GitHub secrets set: `NETLIFY_SITE_ID`, `NETLIFY_AUTH_TOKEN`, `RAILWAY_TOKEN`

## PRD Launch Checklist

- [ ] All 7 public pages shipped
- [ ] Contact API live
- [ ] Resend notification emails tested
- [ ] Portfolio seed data added
- [ ] Sitemap and robots available
- [ ] Security headers active
- [ ] WhatsApp CTA visible on mobile

## Smoke Tests

1. Visit homepage on mobile and desktop
2. Submit contact form — verify email + Supabase row
3. Click WhatsApp float button
4. Filter portfolio by category
5. Run axe DevTools on all pages
6. Run `npm run build` and `pytest -q`
