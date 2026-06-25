import '../css/root.css';
import '../css/reset.css';
import '../css/typography.css';
import '../css/components.css';
import '../css/animations.css';

import { initNav, initWhatsAppFloat, DevCursor, initGlowCards } from './components/nav.js';
import { initReveal } from './animations/reveal.js';
import { prefersReducedMotion } from './utils/helpers.js';

export function bootstrapBase() {
  initNav();
  initWhatsAppFloat();
  initGlowCards();
  initReveal();

  if (!prefersReducedMotion()) {
    new DevCursor();
  }
}
