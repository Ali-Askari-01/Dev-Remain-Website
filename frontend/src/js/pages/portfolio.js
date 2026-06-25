import { bootstrapBase } from '../main.js';
import '../../css/pages/portfolio.css';
import { renderPortfolioGrid, initPortfolioFilters } from '../components/cards.js';
import { initScrollAnimations, initLenis } from '../animations/scroll.js';

bootstrapBase();
renderPortfolioGrid();
initPortfolioFilters();
initScrollAnimations();
initLenis();
