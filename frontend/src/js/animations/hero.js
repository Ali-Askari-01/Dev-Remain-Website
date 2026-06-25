import gsap from 'gsap';
import { SplitText } from 'gsap/SplitText';
import { prefersReducedMotion, isMobile } from '../utils/helpers.js';

gsap.registerPlugin(SplitText);

export function initHeroReveal() {
  const title = document.querySelector('.hero-title');
  if (!title || prefersReducedMotion()) return;

  const split = new SplitText(title, { type: 'lines' });
  gsap.from(split.lines, {
    y: 40,
    opacity: 0,
    duration: 0.9,
    stagger: 0.1,
    ease: 'power3.out',
    delay: 0.2,
  });

  const subtitle = document.querySelector('.hero-subtitle');
  if (subtitle) {
    gsap.from(subtitle, { y: 30, opacity: 0, duration: 0.8, delay: 0.5, ease: 'power3.out' });
  }

  const cta = document.querySelector('.hero-cta');
  if (cta) {
    gsap.from(cta.children, {
      y: 20,
      opacity: 0,
      duration: 0.6,
      stagger: 0.1,
      delay: 0.7,
      ease: 'power3.out',
    });
  }
}

export async function initSplineHero() {
  if (isMobile() || prefersReducedMotion()) return;

  const container = document.querySelector('.hero-visual');
  const splineEl = document.querySelector('spline-viewer');
  if (!container || !splineEl) return;

  const observer = new IntersectionObserver(
    async ([entry]) => {
      if (!entry.isIntersecting) return;
      observer.disconnect();

      try {
        await import('@splinetool/viewer');
        splineEl.setAttribute('loading', 'lazy');
      } catch {
        const fallback = container.querySelector('.hero-fallback');
        if (fallback) fallback.style.display = 'flex';
        if (splineEl) splineEl.style.display = 'none';
      }
    },
    { rootMargin: '100px' }
  );

  observer.observe(container);
}
