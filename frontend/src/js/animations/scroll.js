import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { prefersReducedMotion, isMobile } from '../utils/helpers.js';

gsap.registerPlugin(ScrollTrigger);

export function initScrollAnimations() {
  if (prefersReducedMotion()) return;

  gsap.utils.toArray('.service-card').forEach((card, i) => {
    gsap.from(card, {
      scrollTrigger: {
        trigger: card,
        start: 'top 85%',
        toggleActions: 'play none none none',
      },
      y: 40,
      opacity: 0,
      duration: 0.8,
      delay: i * 0.08,
      ease: 'power3.out',
    });
  });

  if (!isMobile()) {
    const track = document.querySelector('.process-track');
    const section = document.querySelector('.process-section');
    if (track && section) {
      gsap.to(track, {
        x: () => -(track.scrollWidth - window.innerWidth + 64),
        ease: 'none',
        scrollTrigger: {
          trigger: section,
          start: 'top top',
          end: () => `+=${track.scrollWidth}`,
          pin: true,
          scrub: 1,
          anticipatePin: 1,
        },
      });
    }
  }

  gsap.utils.toArray('.form-group').forEach((group, i) => {
    gsap.from(group, {
      scrollTrigger: {
        trigger: group,
        start: 'top 90%',
      },
      y: 30,
      opacity: 0,
      duration: 0.6,
      delay: i * 0.05,
      ease: 'power3.out',
    });
  });
}

export function initLenis() {
  if (prefersReducedMotion() || isMobile()) return null;

  return import('lenis').then(({ default: Lenis }) => {
    const lenis = new Lenis({
      duration: 1.05,
      smoothWheel: true,
      gestureOrientation: 'vertical',
    });

    lenis.on('scroll', ScrollTrigger.update);

    gsap.ticker.add((time) => {
      lenis.raf(time * 1000);
    });
    gsap.ticker.lagSmoothing(0);

    return lenis;
  });
}
