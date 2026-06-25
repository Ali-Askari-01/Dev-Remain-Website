import { bootstrapBase } from '../main.js';
import '../../css/pages/home.css';
import { initLoader } from '../animations/loader.js';
import { initHeroReveal, initSplineHero } from '../animations/hero.js';
import { initScrollAnimations, initLenis } from '../animations/scroll.js';
import { initPortfolioTilt } from '../components/cards.js';

bootstrapBase();

initLoader(() => {
  initHeroReveal();
  initSplineHero();
  initScrollAnimations();
  initLenis();
  initPortfolioTilt();
});
