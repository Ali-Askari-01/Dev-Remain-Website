import { isCoarsePointer } from '../utils/helpers.js';

export function initPortfolioTilt() {
  if (isCoarsePointer()) return;
  document.querySelectorAll('.portfolio-card').forEach((card) => {
    card.addEventListener('mousemove', (e) => {
      const r = card.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width - 0.5;
      const py = (e.clientY - r.top) / r.height - 0.5;
      card.style.transform = `perspective(1000px) rotateX(${-py * 8}deg) rotateY(${px * 10}deg)`;
    });
    card.addEventListener('mouseleave', () => {
      card.style.transform = 'perspective(1000px) rotateX(0) rotateY(0)';
    });
  });
}

export function initPortfolioFilters() {
  const filters = document.querySelectorAll('.filter-btn');
  const cards = document.querySelectorAll('[data-category]');
  if (!filters.length || !cards.length) return;

  filters.forEach((btn) => {
    btn.addEventListener('click', () => {
      const category = btn.dataset.filter;
      filters.forEach((b) => b.classList.toggle('is-active', b === btn));
      cards.forEach((card) => {
        const show = category === 'all' || card.dataset.category === category;
        card.style.display = show ? '' : 'none';
      });
    });
  });
}

export async function renderPortfolioGrid(containerSelector = '#portfolio-grid') {
  const container = document.querySelector(containerSelector);
  if (!container) return;

  const { getApiUrl } = await import('../utils/helpers.js');

  let projects = [];
  try {
    const res = await fetch(`${getApiUrl()}/portfolio`);
    if (res.ok) {
      projects = await res.json();
    }
  } catch {
    // fallback to static data
  }

  if (!projects.length) {
    const { default: staticData } = await import('../../data/portfolio.json');
    projects = staticData;
  }

  container.innerHTML = projects
    .map(
      (p) => `
    <a href="/portfolio/${p.slug}.html" class="portfolio-card hoverable glass-card" data-category="${p.category}" data-reveal>
      <div class="card-thumb" style="background: linear-gradient(135deg, var(--color-surface-2), var(--color-surface));">
        ${p.emoji || '◆'}
      </div>
      <span class="tag">${p.tech_stack?.[0] || p.category}</span>
      <h3>${p.title}</h3>
      <p>${p.short_description}</p>
    </a>
  `
    )
    .join('');

  initPortfolioTilt();
}
