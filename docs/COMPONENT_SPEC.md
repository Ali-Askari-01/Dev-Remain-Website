# HTML/CSS/JS Component Specification — Dev Remain

## 1. Navigation
### HTML
```html
<div class="nav-sentinel" aria-hidden="true"></div>
<header class="site-nav glass-card">
  <a href="/" class="logo">Dev Remain</a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav-menu">Menu</button>
  <nav id="nav-menu" class="nav-menu">
    <a href="/services.html">Services</a>
    <a href="/portfolio.html">Portfolio</a>
    <a href="/about.html">About</a>
    <a href="/contact.html" class="button button-primary">Start a Project</a>
  </nav>
</header>
```

### CSS
```css
.site-nav { position: sticky; top: 0; z-index: 100; }
.site-nav.is-scrolled { backdrop-filter: blur(20px); box-shadow: var(--shadow-sm); }
```

### JS
```js
export function initNav() {
  const toggle = document.querySelector('.nav-toggle');
  const menu = document.querySelector('.nav-menu');
  toggle?.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', String(!open));
    gsap.to(menu, { height: open ? 0 : 'auto', autoAlpha: open ? 0 : 1, duration: 0.35 });
  });
}
```
Use an `IntersectionObserver` on `.nav-sentinel` to toggle `.is-scrolled` when page leaves top.

## 2. Custom Cursor
```js
export class DevCursor {
  constructor() {
    this.el = document.querySelector('.cursor');
    if (!this.el || window.matchMedia('(pointer: coarse)').matches) return;
    window.addEventListener('mousemove', this.onMove.bind(this));
    document.querySelectorAll('.hoverable').forEach(node => {
      node.addEventListener('mouseenter', () => this.el.classList.add('is-large'));
      node.addEventListener('mouseleave', () => this.el.classList.remove('is-large'));
    });
  }
  onMove(e) {
    this.el.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
  }
}
```

## 3. Glass Card
```css
.glass-card {
  position: relative;
  overflow: hidden;
}
.glass-card::before {
  content: '';
  position: absolute;
  inset: 0;
  background: radial-gradient(240px circle at var(--mx,50%) var(--my,50%), rgba(0,212,255,.18), transparent 55%);
  opacity: 0;
  transition: opacity var(--dur-base) var(--ease-standard);
}
.glass-card:hover::before { opacity: 1; }
```

```js
export function initGlowCards() {
  document.querySelectorAll('.glass-card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      card.style.setProperty('--mx', `${e.clientX - r.left}px`);
      card.style.setProperty('--my', `${e.clientY - r.top}px`);
    });
  });
}
```

## 4. Contact Form
### HTML
```html
<form id="contact-form" novalidate>
  <input name="full_name" required minlength="2" placeholder="Your full name" />
  <input name="email" type="email" required placeholder="you@company.com" />
  <input name="phone" placeholder="+92 300 1234567" />
  <input name="company" placeholder="Company name" />
  <select name="service_interest" required>
    <option value="mobile_app">Mobile App</option>
    <option value="ai_automation">AI Automation</option>
    <option value="web_development">Web Development</option>
    <option value="other">Other</option>
  </select>
  <textarea name="message" required minlength="10" maxlength="2000" placeholder="Tell us what you're building"></textarea>
  <input name="website" tabindex="-1" autocomplete="off" class="hp-field" aria-hidden="true" />
  <button type="submit" class="button">Send Message</button>
</form>
```

### CSS Validation States
```css
input:invalid, textarea:invalid, select:invalid { border-color: rgba(239,68,68,.5); }
input:valid, textarea:valid, select:valid { border-color: rgba(34,197,94,.25); }
.error { color: var(--color-danger); font-size: var(--fs-sm); }
```

### JS Submission
```js
export async function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    const res = await fetch('/api/v1/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    });
    const json = await res.json();
    if (res.ok) showToast(json.message, 'success');
    else showToast(json.detail || 'Something went wrong', 'error');
  });
}
```

## 5. Portfolio Card
```html
<article class="portfolio-card hoverable glass-card">
  <img src="/src/assets/images/project.webp" alt="Project screenshot" />
  <span class="tag">Flutter</span>
  <h3>Delivery Platform</h3>
  <p>Cross-platform app shipped for operations and customer ordering.</p>
</article>
```

```js
export function initPortfolioTilt() {
  if (window.matchMedia('(pointer: coarse)').matches) return;
  document.querySelectorAll('.portfolio-card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width - 0.5;
      const py = (e.clientY - r.top) / r.height - 0.5;
      card.style.transform = `perspective(1000px) rotateX(${-py * 8}deg) rotateY(${px * 10}deg)`;
    });
    card.addEventListener('mouseleave', () => card.style.transform = 'perspective(1000px) rotateX(0) rotateY(0)');
  });
}
```

## 6. Scroll Reveal Wrapper
```js
export function initReveal(selector = '[data-reveal]', options = {}) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) entry.target.classList.add('is-visible');
    });
  }, { threshold: options.threshold || 0.15 });
  document.querySelectorAll(selector).forEach(el => io.observe(el));
}
```

## 7. Toast Notification
```js
export function showToast(message, type = 'success') {
  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.textContent = message;
  document.body.appendChild(toast);
  requestAnimationFrame(() => toast.classList.add('is-visible'));
  setTimeout(() => toast.remove(), 3500);
}
```
