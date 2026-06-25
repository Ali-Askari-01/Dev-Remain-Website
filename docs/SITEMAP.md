# Pages, Routes & SEO Meta — Dev Remain

## 1. Routes
- `/index.html`
- `/services.html`
- `/portfolio.html`
- `/portfolio/[project-name].html`
- `/about.html`
- `/contact.html`
- `/privacy-policy.html`
- `/404.html`

## 2. Page Metadata
| Page | Meta Title | Meta Description | Primary Keyword |
|---|---|---|---|
| Home | Dev Remain \| Mobile Apps & AI Automation Karachi | Dev Remain builds mobile apps, AI automations, and high-performance websites for businesses in Karachi and beyond. | mobile app development agency Karachi |
| Services | Services \| Flutter, AI Automation & Web Development | Explore Dev Remain services: Flutter apps, WhatsApp automation, SaaS builds, and modern websites. | Flutter app development Pakistan |
| Portfolio | Portfolio \| Dev Remain Case Studies | See selected work from Dev Remain across mobile apps, AI systems, and web projects. | software agency portfolio Pakistan |
| About | About Dev Remain \| Karachi Software Brothers | Meet the brothers behind Dev Remain, a Karachi-based software agency shipping apps, automations, and websites. | Karachi software agency |
| Contact | Contact Dev Remain \| Start Your Project | Tell us what you need and we’ll get back within 24 hours. WhatsApp-friendly and startup-ready. | contact software agency Karachi |
| Privacy | Privacy Policy \| Dev Remain | Read how Dev Remain handles inquiry data, analytics, and communication. | privacy policy software agency |
| 404 | Page Not Found \| Dev Remain | The page you requested could not be found. Explore our services or contact us. | dev remain 404 |

## 3. Open Graph Rules
- Title mirrors page title but may expand to 60–70 chars.
- Description should match meta description with natural tone.
- OG image size: `1200x630`.
- Use dark branded image with logo + cyan/orange accents.

## 4. JSON-LD — Homepage Organization
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Dev Remain",
  "url": "https://www.devremain.com",
  "logo": "https://www.devremain.com/assets/images/logo-mark.png",
  "sameAs": [
    "https://www.linkedin.com/",
    "https://github.com/"
  ],
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Karachi",
    "addressCountry": "PK"
  }
}
</script>
```

## 5. JSON-LD — Services Page
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Mobile app development, AI automation, web development",
  "provider": {
    "@type": "Organization",
    "name": "Dev Remain"
  },
  "areaServed": ["PK", "AE", "GB", "US"]
}
</script>
```

## 6. Vite MPA Note
Vite supports multi-page applications by defining multiple HTML entry points in `build.rollupOptions.input`. Each page has hardcoded meta tags in its own HTML document; there is no runtime head manager.

## 7. `sitemap.xml`
```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.devremain.com/</loc></url>
  <url><loc>https://www.devremain.com/services.html</loc></url>
  <url><loc>https://www.devremain.com/portfolio.html</loc></url>
  <url><loc>https://www.devremain.com/about.html</loc></url>
  <url><loc>https://www.devremain.com/contact.html</loc></url>
  <url><loc>https://www.devremain.com/privacy-policy.html</loc></url>
</urlset>
```

## 8. `robots.txt`
```txt
User-agent: *
Allow: /
Sitemap: https://www.devremain.com/sitemap.xml
```

## 9. Static Portfolio Detail Convention
Store each published case study as its own HTML file under `/portfolio/` using kebab-case slugs, for example:
- `/portfolio/whatsapp-crm-assistant.html`
- `/portfolio/flutter-delivery-app.html`
