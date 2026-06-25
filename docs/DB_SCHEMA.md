# PostgreSQL Database Schema — Dev Remain

## 1. Enums
```sql
CREATE TYPE service_interest_enum AS ENUM (
  'mobile_app',
  'ai_automation',
  'web_development',
  'other'
);

CREATE TYPE inquiry_status_enum AS ENUM (
  'new',
  'read',
  'replied',
  'archived'
);

CREATE TYPE portfolio_category_enum AS ENUM (
  'mobile_app',
  'ai_automation',
  'web_development',
  'saas'
);
```

## 2. Tables
### inquiries
```sql
CREATE TABLE inquiries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  full_name VARCHAR(100) NOT NULL,
  email VARCHAR(255) NOT NULL,
  phone VARCHAR(20),
  company VARCHAR(100),
  service_interest service_interest_enum NOT NULL,
  message TEXT NOT NULL,
  status inquiry_status_enum NOT NULL DEFAULT 'new',
  ip_address INET,
  honeypot_triggered BOOLEAN NOT NULL DEFAULT FALSE,
  utm_source VARCHAR(100),
  utm_medium VARCHAR(100),
  utm_campaign VARCHAR(100),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ,
  CONSTRAINT inquiries_message_length CHECK (char_length(message) <= 2000)
);
```

### portfolio_projects
```sql
CREATE TABLE portfolio_projects (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(160) NOT NULL,
  slug VARCHAR(180) NOT NULL UNIQUE,
  short_description VARCHAR(280) NOT NULL,
  full_description TEXT NOT NULL,
  tech_stack JSONB NOT NULL DEFAULT '[]'::jsonb,
  thumbnail_url TEXT,
  live_url TEXT,
  github_url TEXT,
  category portfolio_category_enum NOT NULL,
  is_featured BOOLEAN NOT NULL DEFAULT FALSE,
  sort_order INTEGER NOT NULL DEFAULT 0,
  published_at TIMESTAMPTZ
);
```

### contact_rate_limits
```sql
CREATE TABLE contact_rate_limits (
  ip_address INET PRIMARY KEY,
  request_count INTEGER NOT NULL DEFAULT 0,
  window_start TIMESTAMPTZ NOT NULL
);
```

### newsletter_subscribers
```sql
CREATE TABLE newsletter_subscribers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) NOT NULL UNIQUE,
  subscribed_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  is_active BOOLEAN NOT NULL DEFAULT TRUE
);
```

## 3. Indexes
```sql
CREATE INDEX idx_inquiries_email ON inquiries (email);
CREATE INDEX idx_inquiries_status ON inquiries (status);
CREATE INDEX idx_inquiries_created_at ON inquiries (created_at DESC);
CREATE INDEX idx_portfolio_slug ON portfolio_projects (slug);
CREATE INDEX idx_portfolio_published_at ON portfolio_projects (published_at DESC);
CREATE INDEX idx_portfolio_sort_order ON portfolio_projects (sort_order ASC);
CREATE INDEX idx_newsletter_email ON newsletter_subscribers (email);
```

## 4. Alembic Structure
```text
backend/
  alembic.ini
  alembic/
    env.py
    script.py.mako
    versions/
      20260625_01_create_initial_schema.py
```

## 5. Example Initial Migration
```py
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '20260625_01'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.execute("CREATE TYPE service_interest_enum AS ENUM ('mobile_app','ai_automation','web_development','other')")
    op.execute("CREATE TYPE inquiry_status_enum AS ENUM ('new','read','replied','archived')")
    op.execute("CREATE TYPE portfolio_category_enum AS ENUM ('mobile_app','ai_automation','web_development','saas')")
    # create tables here

def downgrade():
    op.drop_table('newsletter_subscribers')
    op.drop_table('contact_rate_limits')
    op.drop_table('portfolio_projects')
    op.drop_table('inquiries')
    op.execute('DROP TYPE portfolio_category_enum')
    op.execute('DROP TYPE inquiry_status_enum')
    op.execute('DROP TYPE service_interest_enum')
```

## 6. Notes
- Keep message max length enforced at API layer and DB check.
- `published_at IS NULL` means draft.
- Store UTM fields for campaign attribution from Meta/Google/WhatsApp campaigns.
