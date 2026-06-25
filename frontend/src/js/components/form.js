const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const phoneRe = /^\+?[0-9\-\s()]{7,20}$/;

export function validateContactForm(data) {
  const errors = {};
  if (!data.full_name || data.full_name.trim().length < 2) {
    errors.full_name = 'Enter your name (at least 2 characters)';
  }
  if (!emailRe.test(data.email || '')) {
    errors.email = 'Enter a valid email';
  }
  if (data.phone && !phoneRe.test(data.phone)) {
    errors.phone = 'Enter a valid phone number';
  }
  if (!data.service_interest) {
    errors.service_interest = 'Select a service';
  }
  if (!data.message || data.message.trim().length < 10) {
    errors.message = 'Message must be at least 10 characters';
  }
  if (data.message && data.message.length > 2000) {
    errors.message = 'Message must be under 2000 characters';
  }
  return errors;
}

function showFieldErrors(form, errors) {
  form.querySelectorAll('.error').forEach((el) => el.remove());
  form.querySelectorAll('.is-invalid').forEach((el) => el.classList.remove('is-invalid'));

  Object.entries(errors).forEach(([field, message]) => {
    const input = form.querySelector(`[name="${field}"]`);
    if (input) {
      input.classList.add('is-invalid');
      const err = document.createElement('span');
      err.className = 'error';
      err.textContent = message;
      input.parentElement?.appendChild(err);
    }
  });
}

export async function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  const honeypot = form.querySelector('[name="website"]');
  if (honeypot) honeypot.value = '';

  const { getApiUrl, captureUtmParams, getWhatsAppUrl } = await import('../utils/helpers.js');
  const { showToast } = await import('../utils/toast.js');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    data.website = honeypot?.value || '';

    const errors = validateContactForm(data);
    if (Object.keys(errors).length) {
      showFieldErrors(form, errors);
      return;
    }

    const submitBtn = form.querySelector('[type="submit"]');
    submitBtn?.classList.add('is-loading');
    submitBtn?.setAttribute('disabled', 'true');

    try {
      const utm = captureUtmParams();
      const res = await fetch(`${getApiUrl()}/contact`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...data, ...utm }),
      });

      const json = await res.json().catch(() => ({}));

      if (res.ok) {
        showToast(json.message || 'Thanks — your message is in. We\'ll get back to you within 24 hours.', 'success');
        form.reset();
        if (honeypot) honeypot.value = '';
      } else if (res.status === 429) {
        showToast('Too many submissions. Please try again later or WhatsApp us.', 'error');
      } else {
        const detail = json.detail;
        const msg = typeof detail === 'string' ? detail : 'Something went wrong. Please try again or message us on WhatsApp.';
        showToast(msg, 'error');
      }
    } catch {
      showToast(
        `Something went wrong. Please try again or message us on WhatsApp.`,
        'error'
      );
      const waLink = form.querySelector('.whatsapp-fallback');
      if (waLink) waLink.focus();
    } finally {
      submitBtn?.classList.remove('is-loading');
      submitBtn?.removeAttribute('disabled');
    }
  });
}
