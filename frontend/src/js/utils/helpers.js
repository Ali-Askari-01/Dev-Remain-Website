export function prefersReducedMotion() {
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
}

export function isMobile() {
  return window.matchMedia('(max-width: 768px)').matches;
}

export function isCoarsePointer() {
  return window.matchMedia('(pointer: coarse)').matches;
}

export function getApiUrl() {
  const base = import.meta.env.VITE_API_URL || '';
  if (base.startsWith('http')) {
    return `${base}/v1`;
  }
  return '/api/v1';
}

export function getWhatsAppUrl(message = 'Hi Dev Remain, I would like to discuss a project.') {
  const number = import.meta.env.VITE_WHATSAPP_NUMBER || '923001234567';
  return `https://wa.me/${number}?text=${encodeURIComponent(message)}`;
}

export function captureUtmParams() {
  const params = new URLSearchParams(window.location.search);
  return {
    utm_source: params.get('utm_source') || null,
    utm_medium: params.get('utm_medium') || null,
    utm_campaign: params.get('utm_campaign') || null,
  };
}
