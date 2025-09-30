# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Zenyu is an all-in-one business management platform specifically designed for Dutch SMBs and ZZP'ers (freelancers). It provides an integrated workflow from lead capture to payment collection, addressing the unique needs of the Dutch market including proper number formatting (€1.234,56), local payment methods (iDEAL, Bancontact), and integration with Dutch bookkeeping software.

## Tech Stack

### Core Infrastructure
- **Runtime**: Node.js 20.11.0 LTS
- **Language**: TypeScript 5.3.x (strict mode enabled)
- **Framework**: Next.js 14.1.x with App Router
- **Database**: PostgreSQL 15.x via Supabase (EU region)
- **Monorepo**: npm workspaces

### Backend Stack
- **API**: Next.js API Routes (RESTful)
- **Authentication**: Supabase Auth
- **File Storage**: Supabase Storage
- **Real-time**: Supabase Realtime
- **Payment Processing**: Stripe Connect Express
- **Email**: MailerSend
- **PDF Generation**: Puppeteer
- **Job Queue**: BullMQ with Redis
- **Validation**: Zod

### Frontend Stack
- **UI Framework**: React 18.2.x
- **Styling**: Tailwind CSS 3.4.x
- **Component Library**: shadcn/ui
- **State Management**: Zustand 4.5.x
- **Form Handling**: React Hook Form with Zod validation

## Development Commands

```bash
# Install dependencies
npm install

# Development
npm run dev          # Start development server
npm run dev:jobs     # Start background job workers

# Database
npm run db:migrate   # Run database migrations
npm run db:seed      # Seed development data
npm run db:reset     # Reset database and reseed

# Testing
npm run test         # Run unit tests
npm run test:e2e     # Run E2E tests with Playwright
npm run test:watch   # Run tests in watch mode

# Code Quality
npm run lint         # Run ESLint
npm run typecheck    # Run TypeScript type checking
npm run format       # Format code with Prettier

# Build & Deploy
npm run build        # Build for production
npm run start        # Start production server
```

## Architecture Overview

Zenyu follows a **modular monolith** architecture organized by domain:

### Project Structure
```
zenyu/
├── apps/
│   ├── web/          # Next.js application
│   └── jobs/         # Background job workers
├── packages/
│   ├── shared/       # Shared types and utilities
│   ├── domain/       # Business logic modules
│   ├── email-templates/
│   └── pdf/          # PDF generation
├── supabase/
│   ├── migrations/   # Database migrations
│   └── functions/    # Edge Functions
```

### Domain Modules
1. **Lead Management**: Contact database, pipeline visualization, KvK integration
2. **Quote Generation**: Template system, PDF generation, Dutch formatting
3. **Payment Processing**: Stripe Connect, iDEAL/Bancontact, invoice generation
4. **Automation Engine**: Email sequences, workflow triggers, task scheduling
5. **Analytics**: Dashboards, reports, business insights

### Key Architectural Patterns
- **Repository Pattern**: All database access through repository layer
- **Domain-Driven Design**: Code organized around business domains
- **Event-Driven**: Domain events for module communication
- **CQRS-Lite**: Separate read models for analytics

## Critical Implementation Details

### Dutch Market Requirements

1. **Number Formatting**: Always use Dutch formatting (€1.234,56)
   ```typescript
   // Use the formatCurrency utility
   import { formatCurrency } from '@/utils/formatters';
   formatCurrency(1234.56) // Returns "€1.234,56"
   ```

2. **KvK Validation**: Chamber of Commerce number validation
   ```typescript
   // KvK numbers are 8 digits
   const kvkPattern = /^[0-9]{8}$/;
   ```

3. **BTW (VAT) Rates**: Support for 0%, 9%, and 21%

### Multi-Tenancy

All data is isolated by organization using Row Level Security (RLS):
```sql
-- Example RLS policy
CREATE POLICY "Users can view own organization data" ON table_name
  FOR SELECT USING (organization_id = auth.jwt()->>'organization_id');
```

### API Patterns

All API endpoints follow RESTful conventions:
- Base URL: `/api/v1`
- Authentication: Bearer token (JWT)
- Response format: `{ data: T, meta?: any }`
- Error format: `{ error: { code: string, message: string } }`

### State Management

Zustand stores follow this pattern:
```typescript
interface StoreState {
  // State
  items: Item[];
  isLoading: boolean;
  error: string | null;
  
  // Actions
  fetchItems: () => Promise<void>;
  createItem: (data: CreateItemDTO) => Promise<void>;
  updateItem: (id: string, data: UpdateItemDTO) => Promise<void>;
  deleteItem: (id: string) => Promise<void>;
}
```

### Testing Strategy

- **Unit Tests**: 80% coverage minimum, all business logic
- **Integration Tests**: API endpoints and database operations
- **E2E Tests**: Critical user journeys (lead→quote→payment)
- Use test-after approach for MVP development speed

## Code Quality Standards

### TypeScript Rules
- Strict mode always enabled
- No `any` types (use `unknown` with type guards)
- Explicit return types for functions
- Interface names without `I` prefix

### Naming Conventions
- **Variables/Functions**: camelCase
- **Classes/Interfaces/Types**: PascalCase
- **Constants**: UPPER_SNAKE_CASE
- **Files**: kebab-case
- **React Components**: PascalCase
- **Database Tables**: snake_case

### Critical Patterns
1. Never access database directly - use repository pattern
2. Always validate input at API boundaries with Zod
3. Use DTOs for API requests/responses
4. Handle errors with custom error classes
5. Log with correlation IDs for request tracking

## Security Considerations

1. **Authentication**: Supabase Auth with JWT tokens
2. **Input Validation**: Zod schemas on all endpoints
3. **SQL Injection**: Use parameterized queries only
4. **XSS Prevention**: Sanitize HTML with DOMPurify
5. **File Uploads**: Validate type, size, and scan content
6. **Rate Limiting**: 100 req/min for public endpoints

## Performance Guidelines

1. **Database Queries**: Use indexes, avoid N+1 queries
2. **Caching**: Redis for frequently accessed data
3. **Real-time**: Subscribe only to necessary channels
4. **Frontend**: Lazy load routes, virtualize long lists
5. **Images**: Use Supabase Storage with CDN

## Deployment Notes

- **Infrastructure**: Self-hosted with Docker
- **Web Server**: LiteSpeed (not NGINX)
- **Process Manager**: PM2 for Node.js
- **Database**: Supabase Cloud (EU region)
- **Monitoring**: Sentry for error tracking

## Common Development Tasks

### Adding a New Feature
1. Create domain module in `packages/domain/src/`
2. Add database migrations in `supabase/migrations/`
3. Create API routes in `apps/web/src/app/api/v1/`
4. Build frontend components in `apps/web/src/components/`
5. Add Zustand store if needed
6. Write tests for business logic

### Creating a Quote Template
1. Templates stored in `quote_templates` table
2. Use Handlebars for variable substitution
3. Generate PDF with Puppeteer
4. Store in Supabase Storage

### Implementing Payment Flow
1. User connects Stripe account via Stripe Connect
2. Create payment link from accepted quote
3. Handle webhooks for payment status
4. Generate invoice automatically
5. Update contact revenue totals

## Troubleshooting

### Common Issues
1. **Dutch Formatting**: Always use formatting utilities, never hardcode
2. **Time Zones**: Default to Europe/Amsterdam
3. **Currency**: Always EUR, no multi-currency support in MVP
4. **File Paths**: Use absolute paths in Docker environment

### Database Connection
- Supabase connection string in `DATABASE_URL`
- Connection pooling handled by Supabase
- Use migrations for schema changes

### Real-time Subscriptions
- Check Supabase Realtime status
- Verify RLS policies allow subscription
- Handle reconnection in frontend

### Organization Creation Issues (409 Conflict)
If users get stuck in onboarding with 409 errors:
1. KvK number already exists (unique constraint)
2. User already has an organization
3. Run `supabase/reset_user_org.sql` to reset test users
4. Check for duplicate KvK numbers in database