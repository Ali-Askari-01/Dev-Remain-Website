# PRD — Dev Remain Website

## 1. Product Summary
Dev Remain needs a premium lead-generation website for a two-brother software agency based in Karachi, Pakistan. The site must convert traffic into qualified inquiries, communicate technical credibility, and show that a small team can still ship serious mobile, AI, and web products. The product is a fast, static, multi-page marketing site backed by a lightweight FastAPI API for contact and portfolio data.

## 2. Business Goals
1. Generate qualified inbound leads for mobile app development, AI automation, web development, and end-to-end SaaS delivery.
2. Build trust with local Pakistani businesses and international founders.
3. Rank for Karachi and Pakistan intent keywords such as:
   - `mobile app development agency Karachi`
   - `Flutter app development Pakistan`
   - `WhatsApp chatbot development Pakistan`
   - `web development company Karachi`
4. Reduce friction for WhatsApp-first prospects while still capturing structured inquiry data.
5. Create a site that can be maintained by a 2-person agency without a CMS.

## 3. Problem Statement
Local prospects often prefer WhatsApp and quick trust signals over long discovery flows. International prospects want strong engineering signals, published apps, and clear delivery capability without agency fluff. Existing low-cost agency sites often look generic, perform poorly on mobile networks, and fail to show product depth. Dev Remain needs a site that feels premium but stays light enough for variable internet speeds common in Pakistan.

## 4. Target Audience
### Persona A — Pakistani SMB Owner (WhatsApp Automation Buyer)
- Owns a retail, clinic, education, logistics, or service business.
- Uses WhatsApp as primary communication channel.
- Wants lead capture, auto-replies, FAQ bots, or CRM-style routing.
- Pain points: missed messages, manual follow-up, limited budget, little technical vocabulary.
- Needs: simple explanations, trust, visible CTA, fast response promise.

### Persona B — International Startup Founder (Affordable Flutter Team)
- Based in GCC, UK, Europe, or North America.
- Wants a lean dev partner to build and ship Flutter apps quickly.
- Pain points: overpriced agencies, unreliable freelancers, poor communication.
- Needs: proof of execution, app store shipping experience, predictable delivery process.

### Persona C — Karachi Local Business (Website Buyer)
- Wants a modern business website or small SaaS dashboard.
- Searches locally and prefers working with an agency in the same city/time zone.
- Pain points: old websites, poor SEO, low trust in vendors.
- Needs: local credibility, Google visibility, simple packages, WhatsApp fallback.

## 5. Product Objectives
- Showcase services clearly in under 30 seconds of scrolling.
- Make contact easy via both form and WhatsApp CTA.
- Demonstrate motion/design sophistication without sacrificing performance.
- Support portfolio storytelling with static case-study pages.
- Allow future extension without a re-platform.

## 6. Core Features with MoSCoW Prioritization
### Must Have
- Multi-page marketing site: Home, Services, Portfolio, About, Contact, Privacy Policy, 404.
- Responsive design optimized for mobile and laptop.
- Contact form with inquiry storage and email notifications.
- WhatsApp fallback CTA on key pages.
- Portfolio listing and project detail pages.
- SEO-ready page titles, descriptions, schema, sitemap, robots.
- Strong performance and accessibility foundations.
- Security basics: rate limiting, honeypot, validation, strict CORS.

### Should Have
- Scroll-based GSAP animations with reduced-motion fallback.
- Sticky navigation with active section/page states.
- Case-study layout for featured projects.
- UTM capture on forms for campaign attribution.
- Success/error toasts and polished submission animation.

### Could Have
- Newsletter signup.
- Google Analytics / Plausible integration.
- Lightweight lead source dashboard in a future internal admin.
- PDF capability statements for enterprise inquiries.

### Won't Have in v1
- CMS.
- User authentication.
- Client portals.
- E-commerce or online payments.
- Blog publishing workflow.
- Full admin dashboard.
- Multilingual site.

## 7. Functional Requirements
### Homepage
- Position Dev Remain in one viewport.
- Present 4 service pillars.
- Show process, selected work, and CTA.

### Services Page
- Explain deliverables by service line.
- Include credibility bullets and CTA blocks.

### Portfolio
- Show published projects with filter by category.
- Allow detail view for each public case study.

### About
- Tell founder story and delivery philosophy.

### Contact
- Offer structured form and WhatsApp option.
- Confirm response within 24 hours.

## 8. Non-Functional Requirements
- Lighthouse > 90 on core pages.
- Works on low-to-mid range Android devices.
- Accessible to WCAG 2.1 AA target.
- Minimal maintenance overhead for a 2-person team.

## 9. Success Metrics
- Contact form submissions per month: baseline target 15+ after launch, stretch 30+.
- Bounce rate: under 45%.
- Average session duration: above 2 minutes.
- Lighthouse score: > 90 on Performance, Best Practices, SEO; > 95 Accessibility.
- Portfolio detail CTR from homepage: at least 8%.
- WhatsApp CTA click-through: at least 5% of sessions from mobile.

## 10. User Journey Summary
1. User lands from Google, LinkedIn, referral, or WhatsApp share.
2. Hero quickly communicates value and specialization.
3. User scrolls services, process, and proofs.
4. User clicks Contact or WhatsApp.
5. Contact submission is confirmed instantly and emailed to agency.
6. Team follows up manually within 24 hours.

## 11. Constraints
- No JS framework; only Vite + vanilla JS.
- No CMS or runtime SSR.
- Must feel premium without Three.js complexity.
- Should be easy to deploy and rollback by a tiny team.

## 12. Launch Scope Checklist
- [ ] All 7 public pages shipped
- [ ] Contact API live
- [ ] Resend notification emails tested
- [ ] Portfolio seed data added
- [ ] Sitemap and robots available
- [ ] Security headers active
- [ ] WhatsApp CTA visible on mobile
