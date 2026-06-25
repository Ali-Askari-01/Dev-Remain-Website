import gsap from 'gsap';
import { prefersReducedMotion } from '../utils/helpers.js';

export function initLoader(onComplete) {
  const loader = document.querySelector('.loader');
  if (!loader || prefersReducedMotion()) {
    document.body.classList.add('is-loaded');
    document.body.classList.remove('is-loading');
    onComplete?.();
    return;
  }

  if (sessionStorage.getItem('dr-loaded')) {
    loader.remove();
    document.body.classList.add('is-loaded');
    document.body.classList.remove('is-loading');
    onComplete?.();
    return;
  }

  document.body.classList.add('is-loading');
  const counterEl = loader.querySelector('.loader-counter');
  const counter = { value: 0 };

  gsap.to(counter, {
    value: 100,
    duration: 1.4,
    ease: 'power2.out',
    onUpdate: () => {
      if (counterEl) counterEl.textContent = Math.round(counter.value);
    },
    onComplete: () => {
      gsap.to(loader, {
        autoAlpha: 0,
        duration: 0.5,
        onComplete: () => {
          loader.remove();
          document.body.classList.add('is-loaded');
          document.body.classList.remove('is-loading');
          sessionStorage.setItem('dr-loaded', '1');
          onComplete?.();
        },
      });
    },
  });
}
