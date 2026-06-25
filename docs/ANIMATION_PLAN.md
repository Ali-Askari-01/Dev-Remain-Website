# Animation & Interaction Specification — Dev Remain

## 1. Principles
- Motion must support storytelling, not delay content.
- Animate only `transform` and `opacity`.
- Avoid animating `width`, `height`, `top`, `left`.
- Use `will-change: transform` only during active animations, then remove it.
- Respect mobile performance and `prefers-reduced-motion`.

## 2. Loader Sequence
### Behavior
1. Numeric counter animates 0 → 100.
2. Loader background fades and scales away.
3. Hero content reveals after loader exit.

### Example
```js
const counter = { value: 0 };

gsap.to(counter, {
  value: 100,
  duration: 1.4,
  ease: 'power2.out',
  onUpdate: () => {
    counterEl.textContent = Math.round(counter.value);
  },
  onComplete: () => {
    gsap.to('.loader', {
      autoAlpha: 0,
      duration: 0.5,
      onComplete: () => document.body.classList.add('is-loaded')
    });
  }
});
```

## 3. Hero Reveal
- Use SplitText lines.
- Each line: `y: 40 → 0`, `opacity: 0 → 1`.
- Stagger: `0.1s`.
- CTA buttons fade/slide in after title.

```js
const split = new SplitText('.hero-title', { type: 'lines' });
gsap.from(split.lines, {
  y: 40,
  opacity: 0,
  duration: 0.9,
  stagger: 0.1,
  ease: 'power3.out'
});
```

## 4. Hero Environment
- Floating Spline object embedded in hero only.
- Ambient glow pulse uses CSS keyframes on pseudo-element.
- Grid lines handled in CSS background.
- Custom cursor: 20px circle default; grows to 60px on `.hoverable`.

## 5. Marquee Ticker
- Pure CSS keyframes.
- No JS.
- Duplicate content items for seamless loop.

```css
@keyframes marquee {
  from { transform: translateX(0); }
  to { transform: translateX(-50%); }
}
```

## 6. Services Section
- Cards animate from bottom on scroll entry.
- `opacity: 0 → 1`, `y: 40 → 0`, staggered.
- Hover glow follows mouse with CSS variable updates.

```js
gsap.from('.service-card', {
  scrollTrigger: {
    trigger: '.services-grid',
    start: 'top 75%'
  },
  y: 40,
  opacity: 0,
  stagger: 0.12,
  duration: 0.8,
  ease: 'power3.out'
});
```

## 7. Process Section
- Horizontal sequence with `pin: true` and `scrub: 1`.
- Cards move left as page scrolls.

```js
const track = document.querySelector('.process-track');
gsap.to(track, {
  x: () => -(track.scrollWidth - window.innerWidth),
  ease: 'none',
  scrollTrigger: {
    trigger: '.process-section',
    start: 'top top',
    end: () => `+=${track.scrollWidth}`,
    pin: true,
    scrub: 1
  }
});
```

## 8. Portfolio Section
- Card hover tilt using JS mouse position.
- Overlay reveal with opacity and translate.
- Only enable tilt on fine pointers.

## 9. Contact Section
- Form group stagger on scroll into view.
- Submit button morphs to loading state.
- Success message reveals with small upward motion.

## 10. Mobile Rules
- Disable ScrollTrigger sequences below `768px`.
- Replace with simple `IntersectionObserver` fade-ins.
- Disable custom cursor on touch devices.
- Reduce blur, glow, and animation duration.

## 11. Reduced Motion Rules
```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

JS behavior:
- Skip Lenis.
- Do not register ScrollTrigger.
- Render final states immediately.

## 12. Performance Rules
- One hero timeline only on initial load.
- Batch scroll reveals by section.
- Destroy hover listeners on low-power mobile if needed.
- Lazy load Spline when hero enters viewport or after first paint.
