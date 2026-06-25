-- Portfolio seed data for Dev Remain
-- Run in Supabase SQL Editor after migrations

INSERT INTO portfolio_projects (title, slug, short_description, full_description, tech_stack, category, is_featured, sort_order, published_at)
VALUES
(
  'WhatsApp AI Assistant',
  'whatsapp-ai-assistant',
  'GPT-powered WhatsApp automation for lead capture, FAQ routing, and 24/7 customer responses.',
  'We built an AI-powered WhatsApp assistant that handles initial inquiries, answers FAQs, captures lead information, and routes complex queries to the right team member.',
  '["Python", "FastAPI", "OpenAI", "WhatsApp API"]'::jsonb,
  'ai_automation',
  true,
  1,
  NOW()
),
(
  'Flutter Delivery App',
  'flutter-mobile-app',
  'Cross-platform mobile app for order tracking, payments, and real-time delivery updates.',
  'We built a Flutter app with a unified codebase for iOS and Android, featuring real-time order tracking, push notifications, and integrated payment processing.',
  '["Flutter", "Firebase", "REST API"]'::jsonb,
  'mobile_app',
  true,
  2,
  NOW()
),
(
  'Agency Marketing Site',
  'agency-website',
  'High-performance marketing website with animations, contact API, and SEO optimization.',
  'We built a multi-page marketing site with scroll-based animations, a contact form backed by FastAPI and PostgreSQL, WhatsApp fallback CTAs, and comprehensive SEO.',
  '["Vite", "GSAP", "FastAPI", "PostgreSQL"]'::jsonb,
  'web_development',
  true,
  3,
  NOW()
),
(
  'SaaS Operations Dashboard',
  'saas-dashboard',
  'Internal dashboard for workflow automation, analytics, and team task management.',
  'We built a custom SaaS dashboard that centralizes task management, workflow automation, and real-time analytics for the operations team.',
  '["React", "Node.js", "PostgreSQL"]'::jsonb,
  'saas',
  false,
  4,
  NOW()
)
ON CONFLICT (slug) DO NOTHING;
