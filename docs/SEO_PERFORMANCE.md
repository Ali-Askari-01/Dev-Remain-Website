# SEO & Performance Plan — Dev Remain

## 1. SEO Target Keywords
### Homepage
- mobile app development agency Karachi
- Flutter app development Pakistan
- WhatsApp chatbot development Pakistan

### Services
- AI automation agency Pakistan
- web development company Karachi
- custom software development Karachi

### Portfolio
- Flutter case study Pakistan
- software agency portfolio Karachi

## 2. Meta Strategy for Vite MPA
Each HTML page owns its own title, description, canonical, OG, and schema markup. There is no client-side meta management. This avoids JS-dependent SEO issues and keeps crawl behavior predictable.

## 3. Schema Markup
- Homepage: `Organization`
- Homepage/footer or contact page: `LocalBusiness`
- Services page: `Service`
- Portfolio detail pages: `CreativeWork` or `SoftwareApplication` where relevant

## 4. Local SEO Actions
- Set up Google Search Console immediately after launch.
- Submit `sitemap.xml`.
- Create and verify Google Business Profile.
- Standardize NAP details across Google, LinkedIn, GitHub, and directory listings.
- Mention Karachi clearly in homepage copy and footer.

## 5. Backlink Strategy
- GitHub organization profile.
- LinkedIn company page and founder profiles.
- PakWheels/OLX business listing only if relevant and reputable.
- Community presence: GDG Karachi, NIC Karachi, local startup groups.
- Product launch pages or case studies on Medium/Hashnode linking back.

## 6. Vite Build Optimizations
```js
build: {
  cssCodeSplit: true,
  sourcemap: false,
  rollupOptions: {
    output: {
      manualChunks: {
        vendor_motion: ['gsap', 'lenis']
      }
    }
  }
}
```

## 7. Image Strategy
- Use WebP by default.
- Explicit `width` and `height` attributes to reduce CLS.
- `loading="lazy"` for below-fold images.
- Keep hero image count minimal because Spline already adds weight.

## 8. Font Strategy
- Load Clash Display and Inter with `font-display: swap`.
- Preload only the most critical heading/body font files.
- Limit weights to what is actually used.

## 9. GSAP Loading Strategy
- Import via npm bundle, not CDN.
- Initialize only after DOM ready.
- Do not load heavy timelines in `<head>`.

## 10. Lazy Spline Embed
```js
const hero3d = document.querySelector('[data-spline-placeholder]');
const io = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (!entry.isIntersecting) return;
    hero3d.innerHTML = '<spline-viewer url="https://prod.spline.design/scene/scene.splinecode"></spline-viewer>';
    io.disconnect();
  });
}, { rootMargin: '200px' });
io.observe(hero3d);
```

## 11. Performance Targets
- Lighthouse Performance > 90
- Accessibility > 95
- Best Practices > 90
- SEO = 100
- Homepage total transfer under 2MB

## 12. `.lighthouserc.json`
```json
{
  "ci": {
    "collect": {
      "numberOfRuns": 3,
      "url": [
        "http://localhost:4173/",
        "http://localhost:4173/contact.html"
      ]
    },
    "assert": {
      "assertions": {
        "categories:performance": ["warn", {"minScore": 0.9}],
        "categories:accessibility": ["warn", {"minScore": 0.95}],
        "categories:best-practices": ["warn", {"minScore": 0.9}],
        "categories:seo": ["error", {"minScore": 1}]
      }
    }
  }
}
```
