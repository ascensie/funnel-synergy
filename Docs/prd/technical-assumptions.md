# Technical Assumptions

## Repository Structure: Monorepo

We will use a monorepo structure to maintain all Zenyu code in a single repository, enabling seamless code sharing between frontend and backend, synchronized deployments, and simplified dependency management for our small team.

## Service Architecture

CRITICAL DECISION - We will build Zenyu as a modular monolith, organizing code into clear domain modules (leads, quotes, payments, automation) within a single deployable application. This approach provides the organization benefits of microservices while avoiding their operational complexity, with the flexibility to extract modules into separate services as we scale.

## Testing Requirements

CRITICAL DECISION - We will implement a pragmatic test-after approach for MVP development speed:

Development Approach: Write feature code first, tests immediately after
Unit Tests: All financial calculations and business logic (target 80% coverage)
Integration Tests: Payment flows and external integrations (Mollie, Resend, KvK)
E2E Tests: Core user journey: lead → quote → payment
Manual Testing: UI/UX refinements and edge cases
Test Data: Dedicated test datasets with Dutch-specific scenarios
Performance Tests: Load testing before launch (1,000 concurrent users minimum)

## Additional Technical Assumptions and Requests

Database & Backend Platform: Supabase for PostgreSQL database, authentication, real-time subscriptions, and file storage
Authentication: Supabase Auth with email/password, magic links, and optional OAuth providers
API Design: RESTful API with Supabase auto-generated APIs + custom Edge Functions for business logic
File Storage: Supabase Storage for quote PDFs, logos, and attachments
Real-time Features: Supabase Realtime for live pipeline updates and team collaboration
Frontend State: Zustand for local state + Supabase real-time subscriptions for shared state
Email Service: Resend for transactional emails with React Email templates
Background Jobs: Supabase Edge Functions with pg_cron for scheduled tasks
Row Level Security: Leverage Supabase RLS for multi-tenant data isolation
Development Workflow: GitHub Flow with PR reviews, automated CI/CD pipeline
Infrastructure: Vercel for frontend hosting + Supabase cloud (EU region for GDPR)
Payment Processing: Mollie or Stripe as primary PSP for iDEAL/Bancontact integration
Monitoring: Sentry for error tracking, Supabase Dashboard for database monitoring
