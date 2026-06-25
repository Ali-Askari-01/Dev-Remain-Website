export function initReveal(selector = '[data-reveal]', options = {}) {
  const elements = document.querySelectorAll(selector);
  if (!elements.length) return;

  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: options.threshold || 0.15 }
  );

  elements.forEach((el) => io.observe(el));
}
