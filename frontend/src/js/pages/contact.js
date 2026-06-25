import { bootstrapBase } from '../main.js';
import '../../css/pages/contact.css';
import { initContactForm } from '../components/form.js';
import { initScrollAnimations, initLenis } from '../animations/scroll.js';

bootstrapBase();
initContactForm();
initScrollAnimations();
initLenis();
