# Design System & CSS Architecture — Dev Remain

## 1. Design Principles
- Dark-only interface is intentional because it aligns with the premium technical brand and reduces design overhead for a 2-person team.
- Cyan + orange creates differentiation from generic blue-only agency sites.
- Glassmorphism is used sparingly on cards, nav, and CTA panels; it should support hierarchy, not reduce readability.

## 2. Paste-Ready `:root`
```css
:root {
  /* Colors */
  --color-bg: #080810;
  --color-surface: #0F0F1C;
  --color-surface-2: #151528;
  --color-primary: #00D4FF;
  --color-secondary: #FF6B35;
  --color-text: #F0F0FF;
  --color-muted: #6B6B85;
  --color-success: #22c55e;
  --color-danger: #ef4444;
  --color-border: rgba(240, 240, 255, 0.08);
  --color-glass-border: rgba(0, 212, 255, 0.08);
  --color-glass-bg: rgba(15, 15, 28, 0.60);

  /* Typography */
  --font-heading: 'Clash Display', system-ui, sans-serif;
  --font-body: 'Inter', system-ui, sans-serif;
  --fs-xs: clamp(0.75rem, 0.72rem + 0.15vw, 0.82rem);
  --fs-sm: clamp(0.875rem, 0.84rem + 0.2vw, 0.95rem);
  --fs-md: clamp(1rem, 0.96rem + 0.25vw, 1.08rem);
  --fs-lg: clamp(1.125rem, 1.04rem + 0.45vw, 1.35rem);
  --fs-xl: clamp(1.5rem, 1.2rem + 1vw, 2rem);
  --fs-2xl: clamp(2rem, 1.4rem + 2vw, 3.25rem);
  --fs-3xl: clamp(2.75rem, 1.8rem + 3vw, 4.75rem);

  /* Spacing: 4px base */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-5: 1.25rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --space-10: 2.5rem;
  --space-12: 3rem;
  --space-16: 4rem;
  --space-20: 5rem;
  --space-24: 6rem;

  /* Radius */
  --radius-sm: 0.5rem;
  --radius-md: 0.875rem;
  --radius-lg: 1.25rem;
  --radius-xl: 1.75rem;
  --radius-pill: 999px;

  /* Shadows */
  --shadow-sm: 0 10px 30px rgba(0, 0, 0, 0.18);
  --shadow-md: 0 20px 50px rgba(0, 0, 0, 0.24);
  --shadow-glow-cyan: 0 0 0 1px rgba(0, 212, 255, 0.08), 0 10px 40px rgba(0, 212, 255, 0.14);
  --shadow-glow-orange: 0 10px 40px rgba(255, 107, 53, 0.18);

  /* Motion */
  --dur-fast: 160ms;
  --dur-base: 280ms;
  --dur-slow: 520ms;
  --ease-standard: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --ease-emphasized: cubic-bezier(0.2, 0.8, 0.2, 1);

  /* Layout */
  --container: min(1120px, calc(100vw - 2rem));
  --nav-height: 4.5rem;
}
```

## 3. Core Utilities
```css
.glass-card {
  background: rgba(15, 15, 28, 0.6);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(0, 212, 255, 0.08);
  box-shadow: var(--shadow-sm);
}

.container { width: var(--container); margin-inline: auto; }
.stack > * + * { margin-top: var(--space-4); }
.section { padding-block: var(--space-20); }
```

## 4. Typography Rules
- Headings use Clash Display.
- Body, forms, nav, captions use Inter.
- Max paragraph line length: 68ch.
- Heading tracking slightly negative; body letter spacing neutral.

## 5. Layout Patterns
### Grid
```css
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-8); }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-6); }
```

### Flex
```css
.row-between { display: flex; align-items: center; justify-content: space-between; gap: var(--space-4); }
.chips { display: flex; flex-wrap: wrap; gap: var(--space-2); }
```

## 6. Component States
```css
.button {
  transition: transform var(--dur-base) var(--ease-standard),
              background-color var(--dur-base) var(--ease-standard),
              box-shadow var(--dur-base) var(--ease-standard);
}
.button:hover { transform: translateY(-2px); }
.button:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 3px; }
.button:active { transform: translateY(0); }
.button:disabled { opacity: .55; cursor: not-allowed; }
```

## 7. Responsive Rules
- Collapse 3-column grids to 1 column below `768px`.
- Reduce decorative blur and box shadows on low-end mobile.
- Hero type scales via `clamp()`; no breakpoint-specific font overrides unless necessary.

## 8. Theme Decision
Dark theme only is a deliberate brand decision. Dev Remain sells engineering execution and modern product craft; a single premium dark mode reinforces memorability, reduces QA cost, and avoids maintaining a second visual system that adds no direct business value in v1.
