# Zenyu Product Requirements Document (PRD)

## Goals and Background Context

### Goals

Launch Zenyu as the leading all-in-one business management platform for Dutch SMBs and ZZP'ers within 6 months
Achieve product-market fit by solving the core workflow from lead capture to payment collection in one integrated system
Capture 100 paying customers in first 6 months with <5% monthly churn
Enable Dutch small businesses to save 5+ hours per week on administrative tasks
Establish Zenyu as the trusted local alternative to complex international tools like GoHighLevel
Build foundation for Benelux expansion with scalable, multi-tenant architecture

### Background Context

Dutch small businesses and ZZP'ers currently waste 20-30% of potential revenue due to fragmented tools and poor lead follow-up. They juggle disconnected systems like Mailchimp for email, Calendly for bookings, MoneyBird for invoicing, and Excel for tracking - leading to lost leads, delayed payments, and 40+ hours monthly on manual data entry.
International solutions like GoHighLevel fail the Dutch market with incorrect number formatting (€1,000.50 vs €1.000,50), missing local payment methods (iDEAL, Bancontact), lack of integration with mandatory Dutch bookkeeping software, and overwhelming complexity for non-technical users. Meanwhile, existing Dutch tools solve only single problems rather than the complete business workflow. Zenyu brings "rust in je onderneming" (peace to your business) by providing one simple, integrated system designed specifically for Dutch business culture and requirements.

## Change Log

| Date | Version | Description | Author |
| --- | --- | --- | --- |
| [Today] | 1.0 | Initial PRD Creation | John (PM) |
| [Today] | 1.1 | Added recommended fixes from PM checklist | John (PM) |

## Requirements

### Functional

FR1: The system shall provide a visual deals pipeline with drag-and-drop functionality to manage leads through customizable stages from initial contact to closed sale.
FR2: The system shall unify incoming leads from multiple sources (email, web forms, social media, Google ads) into a single inbox with automatic source tracking.
FR3: The system shall enable contact import via CSV/Excel with automatic KvK (Chamber of Commerce) number validation and business data enrichment.
FR4: The system shall track all customer interactions including email opens, website visits, and communication history across all channels in a unified timeline view.
FR5: The system shall generate professional multi-page quotes using customizable templates with automatic Dutch number formatting (€1.234,56) and company branding.
FR6: The system shall create hosted payment pages with iDEAL and Bancontact integration for direct quote-to-payment conversion.
FR7: The system shall automatically calculate BTW (VAT) with correct rates and generate tax-compliant invoices linked to quotes.
FR8: The system shall send automated follow-up emails for quotes after configurable time periods with customizable Dutch-language templates.
FR9: The system shall trigger automated payment reminders and thank you messages based on payment status.
FR10: The system shall track revenue per contact and maintain a complete financial history for each customer.
FR11: The system shall provide basic workflow automation for common tasks like lead assignment, status updates, and email sequences.
FR12: The system shall export financial data in formats compatible with Dutch bookkeeping software (Exact, Twinfield, Snelstart).

### Non Functional

NFR1: The system shall maintain 99.9% uptime excluding scheduled maintenance windows.
NFR2: All page loads shall complete within 3 seconds on standard broadband connections.
NFR3: API response times shall not exceed 200ms for 95% of requests under normal load.
NFR4: The system shall be fully GDPR/AVG compliant with data residency in EU data centers.
NFR5: All financial calculations shall be accurate to €0.01 with proper rounding for Dutch tax requirements.
NFR6: The user interface shall be available in both Dutch and English languages.
NFR7: The system shall support 10,000 concurrent users without performance degradation.
NFR8: All sensitive data shall be encrypted at rest (AES-256) and in transit (TLS 1.3).
NFR9: The system shall maintain audit logs for all financial transactions for 7 years per Dutch requirements.
NFR10: The platform shall be accessible on mobile devices through responsive web design.
NFR11: Password requirements shall enforce minimum 12 characters with complexity rules.
NFR12: The system shall integrate with iDEAL/Bancontact APIs with automatic failover to backup payment provider.
NFR13: The system shall handle up to 10,000 transactions per day during peak periods.
NFR14: Customer personal data shall be retained for 3 years after last activity per GDPR requirements.
NFR15: Email history shall be retained for 2 years with option for customer data export.
NFR16: System backups shall run daily with 30-day retention and <4 hour recovery time objective (RTO).
NFR17: The system shall maintain 99.99% data durability with point-in-time recovery capability.

## User Interface Design Goals

### Overall UX Vision

Zenyu embodies "digital rust" (digital peace) through a calming, intuitive interface that makes complex business operations feel effortless. The design philosophy centers on radical simplicity - what takes 20 clicks in GoHighLevel takes 3 in Zenyu. Every interaction should feel natural to non-technical Dutch business owners, with zero learning curve for core tasks.

### Key Interaction Paradigms

Progressive Disclosure: Show only what's needed for the current task, with advanced options available but not overwhelming
Visual Workflow: Drag-and-drop pipelines and visual automation builders replace complex configuration screens
One-Click Actions: Common tasks (send quote, follow up, mark paid) accessible within single clicks from any relevant screen
Smart Defaults: Pre-configured with Dutch business best practices - users succeed without configuration
Contextual Help: Inline tooltips in Dutch explain features without requiring documentation

### Core Screens and Views

Login Screen with "Welkom terug" messaging
Dashboard - Single view of business health (new leads, pending quotes, awaiting payment)
Pipeline View - Visual kanban board for lead management
Contact Detail Page - 360° customer view with all interactions and actions
Quote Builder - Clean, distraction-free document creation
Automation Center - Visual workflow builder with pre-built Dutch templates
Settings Page - Organized by task, not technical categories
Error States - Consistent error handling with Dutch-first messaging and clear recovery actions

### Accessibility: WCAG AA

The platform will meet WCAG AA standards with specific attention to:

Color contrast minimum 4.5:1 for normal text, 3:1 for large text
Focus indicators visible on all interactive elements
Skip navigation links for keyboard users
Form labels and error messages associated with inputs
Alt text for all informational images
Large, clear touch targets for mobile use (minimum 44x44 pixels)
Screen reader compatibility for all core functions
Keyboard navigation throughout the application
Priority guidelines: Focus on perceivable, operable, and understandable principles

### Branding

Zenyu's visual identity reflects calm professionalism:

Soft, muted color palette with accent colors for actions
Clean typography that works in both Dutch and English
Subtle animations that guide without distracting
White space used liberally to reduce cognitive load
Icons that are universally understood, avoiding cultural ambiguity

### Target Device and Platforms: Web Responsive

Desktop-first design (primary use case) optimized for 1920x1080 and 1366x768
Tablet-responsive for business owners checking status on the go
Mobile-responsive for critical actions (view lead, update status, send quick response)
Progressive Web App capabilities for mobile installation
Tested on Chrome, Safari, Firefox, Edge (last 2 versions)

## Technical Assumptions

### Repository Structure: Monorepo

We will use a monorepo structure to maintain all Zenyu code in a single repository, enabling seamless code sharing between frontend and backend, synchronized deployments, and simplified dependency management for our small team.

### Service Architecture

CRITICAL DECISION - We will build Zenyu as a modular monolith, organizing code into clear domain modules (leads, quotes, payments, automation) within a single deployable application. This approach provides the organization benefits of microservices while avoiding their operational complexity, with the flexibility to extract modules into separate services as we scale.

### Testing Requirements

CRITICAL DECISION - We will implement a pragmatic test-after approach for MVP development speed:

Development Approach: Write feature code first, tests immediately after
Unit Tests: All financial calculations and business logic (target 80% coverage)
Integration Tests: Payment flows and external integrations (Mollie, Resend, KvK)
E2E Tests: Core user journey: lead → quote → payment
Manual Testing: UI/UX refinements and edge cases
Test Data: Dedicated test datasets with Dutch-specific scenarios
Performance Tests: Load testing before launch (1,000 concurrent users minimum)

### Additional Technical Assumptions and Requests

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

## Epic List

Epic 1: Foundation & Authentication - Establish project infrastructure, user authentication, and basic application shell with company/user profile management
Epic 2: Lead & Contact Management - Create lead capture, contact database, unified inbox, and visual pipeline for managing prospects through stages
Epic 3: Quote System & Document Generation - Build quote creation with templates, PDF generation, Dutch formatting, and quote tracking/versioning
Epic 4: Payment Integration & Invoice Management - Integrate iDEAL/Bancontact payments, create hosted payment pages, and connect quotes to invoices with BTW calculation
Epic 5: Basic Automation & Communication - Implement email automation for quote follow-ups, payment reminders, and simple workflow triggers
Epic 6: Dashboard & Analytics - Create business overview dashboard showing pipeline health, revenue tracking, and basic performance metrics

## Epic 1: Foundation & Core Infrastructure

### Epic Goal:

Establish project setup, authentication, and basic user management with Supabase integration. This foundation enables all future features while delivering immediate value through user onboarding and company profile management. All subsequent epics depend on this infrastructure.

### Story 1.1: Project Initialization & Setup

As a developer,
I want to initialize the Zenyu monorepo with all necessary configurations,
so that the team can start development with a consistent environment.

Acceptance Criteria:

Monorepo initialized with npm workspaces or Turborepo
Folder structure created:

apps/web - Next.js frontend application
apps/api - Backend API (if needed beyond Supabase)
packages/ui - Shared UI components
packages/shared - Shared types and utilities
packages/email - React Email templates


TypeScript configured with shared tsconfig
ESLint and Prettier configured with Dutch comments support
Git repository initialized with .gitignore
README.md with setup instructions created
Development environment runs with single command

### Story 1.2: Supabase Integration & Database Schema

As a developer,
I want to set up Supabase with initial database schema,
so that we have authentication and data storage ready.

Acceptance Criteria:

Supabase project created in EU region
Initial database schema created:

organizations table (company data with KvK number)
users table extending Supabase auth
user_roles table for permissions


Row Level Security (RLS) policies configured for multi-tenancy
Database migrations setup with Supabase CLI
Environment variables configured for local development
Connection tested from Next.js application

### Story 1.3: Authentication Flow Implementation

As a business owner,
I want to register and login to Zenyu,
so that I can access my business management tools securely.

Acceptance Criteria:

Registration page with email/password in Dutch
Email verification flow using Resend
Login page with "remember me" option
Password reset functionality
Magic link login option enabled
Dutch error messages for all auth states
Successful login redirects to dashboard
Session management with Supabase Auth

### Story 1.4: Company Profile & User Management

As a business owner,
I want to set up my company profile and invite team members,
so that my whole team can use Zenyu together.

Acceptance Criteria:

Company onboarding flow after first login
Company profile form with:

Company name and KvK number
BTW number
Address information
Logo upload to Supabase Storage


KvK validation and auto-complete
User can invite team members by email
Role assignment (Admin, User, Read-only)
Invited users receive Dutch email via Resend
Team members list with management options

### Story 1.5: Basic Navigation & Layout

As a user,
I want intuitive navigation and a clean layout,
so that I can easily access all Zenyu features.

Acceptance Criteria:

Responsive layout with mobile support
Main navigation with sections:

Dashboard (placeholder)
Leads (placeholder)
Quotes (placeholder)
Settings


User menu with profile and logout
Company switcher if user has multiple organizations
Dutch and English language toggle
Loading states and error boundaries
Consistent Zenyu branding applied

## Epic 2: Lead & Contact Management

### Epic Goal:

Create a unified system for capturing, organizing, and managing leads from multiple sources. This epic delivers the core CRM functionality that enables users to never lose a lead again, with visual pipeline management and comprehensive contact profiles.

### Story 2.1: Contact Database Foundation

As a business owner,
I want to store and manage all my contacts in one place,
so that I have a centralized customer database.

Acceptance Criteria:

Database schema for contacts:

Basic info (name, email, phone, company)
Custom fields support
Tags and categories
Contact source tracking


Contact list view with:

Search functionality
Filter by tags/source/date
Pagination
Sort options


Individual contact creation form
Contact detail page showing all information
Edit and delete functionality
Dutch formatting for phone numbers

### Story 2.2: Lead Capture & Import

As a business owner,
I want to import existing contacts and capture new leads,
so that I can populate my database quickly.

Acceptance Criteria:

CSV/Excel import functionality
Column mapping interface in Dutch
KvK number validation during import
Duplicate detection and merge options
Web form creation for lead capture
Form embedding instructions
Lead source automatically tagged
Import progress indicator
Error handling with clear Dutch messages

### Story 2.3: Visual Pipeline Management

As a business owner,
I want to see and manage my leads in a visual pipeline,
so that I can track progress from lead to customer.

Acceptance Criteria:

Kanban-style pipeline view
Default stages:

Nieuw (New)
Contact Gemaakt (Contacted)
Offerte Verstuurd (Quote Sent)
In Onderhandeling (Negotiating)
Gewonnen/Verloren (Won/Lost)


Drag-and-drop between stages
Custom pipeline stages configuration
Lead cards show key information
Quick actions on hover (email, call, note)
Pipeline filters and search
Real-time updates with Supabase

### Story 2.4: Unified Communication Inbox

As a business owner,
I want to see all communications with a contact in one place,
so that I have complete context for every interaction.

Acceptance Criteria:

Email integration setup (IMAP/SMTP)
Email sync with contact matching
Unified timeline view per contact:

Emails sent/received
Notes and activities
Status changes
Future: WhatsApp, social


Manual note addition
Activity logging (calls, meetings)
Email composition from contact page
Communication history search

### Story 2.5: Contact Insights & Activity Tracking

As a business owner,
I want to see contact engagement and value,
so that I can prioritize my efforts.

Acceptance Criteria:

Activity tracking implementation:

Email opens (via Resend webhooks)
Website visits (with tracking pixel)
Document views


Contact insights dashboard:

Total revenue per contact
Last interaction date
Engagement score
Deal stage history


Upcoming tasks/reminders per contact
Contact timeline with all activities
Revenue field with Dutch currency formatting

## Epic 3: Quote System & Document Generation

### Epic Goal:

Build a professional quote creation system with beautiful templates, Dutch business formatting, and PDF generation. This epic enables users to create quotes that win deals, with proper Dutch formatting and company branding.

### Story 3.1: Quote Template System

As a business owner,
I want professional quote templates with my branding,
so that I can create beautiful quotes quickly.

Acceptance Criteria:

Quote template data model:

Header/footer sections
Content blocks
Variable placeholders
Styling options


Default Dutch quote template
Template customization interface:

Logo upload to Supabase Storage
Color scheme selection
Font choices
Custom CSS option


Template preview functionality
Save multiple templates
Template selection during quote creation

### Story 3.2: Quote Builder Interface

As a business owner,
I want an easy-to-use quote builder,
so that I can create detailed quotes without technical knowledge.

Acceptance Criteria:

Multi-page quote support
Drag-and-drop content blocks:

Rich text sections
Product/service tables
Images and media
Terms and conditions


Variable insertion:

Contact details
Company information
Dynamic dates
Custom fields


Real-time preview
Auto-save functionality
Dutch spell check integration

### Story 3.3: Product & Pricing Management

As a business owner,
I want to manage my products and services with pricing,
so that I can quickly add them to quotes.

Acceptance Criteria:

Product/service database:

Name, description, price
BTW percentage
Units and quantities
Categories


Product management interface
Quick-add products to quotes
Price calculations with:

Subtotals
BTW calculations (9%, 21%, 0%)
Discounts (percentage or fixed)
Total with Dutch formatting (€1.234,56)


Optional prices and packages
Recurring vs one-time pricing

### Story 3.4: Quote Finalization & Delivery

As a business owner,
I want to send professional quotes to customers,
so that they can review and accept them easily.

Acceptance Criteria:

PDF generation with exact formatting
Quote versioning system
Unique quote numbers (format: Q-2024-0001)
Multiple delivery options:

Email via Resend
Shareable link
PDF download


Quote status tracking:

Draft
Sent
Viewed
Accepted/Rejected
Expired


Expiry date settings
View tracking with notifications

### Story 3.5: Quote Acceptance & Signatures

As a customer,
I want to review and accept quotes online,
so that I can quickly proceed with the service.

Acceptance Criteria:

Hosted quote page with company branding
Mobile-responsive quote viewing
Accept/reject buttons
Optional digital signature
Terms acceptance checkbox
Comments field for customer
Automatic status update on acceptance
Confirmation emails to both parties
Accepted quote locks from editing

## Epic 4: Payment Integration & Invoice Management

### Epic Goal:

Integrate Dutch payment methods and create a seamless quote-to-cash flow. This epic enables businesses to get paid faster with automatic payment processing, professional invoices, and proper bookkeeping integration.

### Story 4.1: Payment Provider Integration

As a developer,
I want to integrate Mollie for Dutch payment methods,
so that customers can pay with iDEAL and other local methods.

Acceptance Criteria:

Mollie account setup and API integration
Payment methods enabled:

iDEAL (all Dutch banks)
Bancontact (Belgian customers)
Credit cards (Visa, Mastercard)
SEPA Direct Debit (recurring)


Webhook handling for payment status
Payment status synchronization
Test mode for development
Error handling and logging
Payment method configuration per organization

### Story 4.2: Payment Page Creation

As a business owner,
I want branded payment pages for my quotes,
so that customers can pay immediately after acceptance.

Acceptance Criteria:

Payment page generation from accepted quotes
Company branding applied:

Logo and colors
Custom thank you message


Payment amount from quote total
Payment description in Dutch
Mobile-responsive payment flow
Multiple payment method selection
Return URLs for success/failure
Payment status real-time updates

### Story 4.3: Invoice Generation

As a business owner,
I want automatic invoice creation from paid quotes,
so that my administration is always complete.

Acceptance Criteria:

Invoice data model with Dutch requirements:

Factuurnummer (sequential)
BTW breakdown
Payment terms
Company details


Automatic invoice on payment
Manual invoice creation option
Invoice PDF generation
Credit note functionality
Invoice templates with branding
Dutch legal requirements met

### Story 4.4: Payment Tracking & Reminders

As a business owner,
I want automated payment follow-ups,
so that I get paid on time without manual work.

Acceptance Criteria:

Payment status tracking:

Awaiting payment
Partially paid
Paid
Overdue


Automated reminder sequences:

Friendly reminder (7 days)
Second reminder (14 days)
Final notice (30 days)


Reminder templates in Dutch
Manual reminder sending
Payment history per contact
Overdue payment dashboard

### Story 4.5: Bookkeeping Integration

As a business owner,
I want to export data to my bookkeeping software,
so that my accountant has accurate information.

Acceptance Criteria:

Export formats supported:

CSV with Dutch decimal notation
UBL format for e-invoicing
PDF bulk export


Configurable export fields
Date range selection
Export history tracking
Scheduled automatic exports
Integration guides for:

Exact Online
Twinfield
Snelstart


## Epic 5: Basic Automation & Communication

### Epic Goal:

Implement time-saving automations that run the business while owners focus on their work. This epic delivers the "set it and forget it" functionality that makes Zenyu indispensable for busy entrepreneurs.

### Story 5.1: Email Automation Engine

As a business owner,
I want automated email sequences,
so that leads are nurtured without manual effort.

Acceptance Criteria:

Automation trigger system:

Time-based (after X days)
Event-based (status change)
Date-based (birthdays, anniversaries)


Email template builder with React Email
Variable substitution in templates
Automation workflow UI
Test mode for automations
Pause/resume functionality
Analytics per automation

### Story 5.2: Quote Follow-up Automation

As a business owner,
I want automatic quote follow-ups,
so that no opportunity is lost due to lack of follow-up.

Acceptance Criteria:

Default follow-up sequence:

3 days: "Did you receive?"
7 days: "Any questions?"
14 days: "Special offer"
30 days: "Final check"


Customizable timing and messages
Stop on quote acceptance
Different sequences per quote type
Follow-up analytics
Manual override option

### Story 5.3: Lead Nurturing Workflows

As a business owner,
I want to nurture cold leads automatically,
so that they become warm prospects over time.

Acceptance Criteria:

Lead scoring implementation
Nurture campaign builder
Content library for emails
Segmentation rules
Campaign performance tracking
Unsubscribe handling
GDPR compliance features

### Story 5.4: Task Automation

As a business owner,
I want routine tasks automated,
so that nothing falls through the cracks.

Acceptance Criteria:

Task creation triggers:

New lead assigned
Quote sent
Payment overdue
Customer birthday


Task assignment rules
Due date calculations
Task notification system
Recurring task support
Task templates

### Story 5.5: Review Management Automation

As a business owner,
I want to automatically request reviews from happy customers,
so that I build social proof.

Acceptance Criteria:

Review request triggers:

X days after payment
After positive interaction


Sentiment pre-check system
Positive → Google/Facebook review
Negative → Internal feedback form
Review link generation
Review monitoring dashboard
Thank you automation for reviewers

## Epic 6: Dashboard & Analytics

### Epic Goal:

Create insightful dashboards that give business owners instant clarity on their business health. This epic transforms raw data into actionable insights, helping users make better business decisions.

### Story 6.1: Business Overview Dashboard

As a business owner,
I want a clear overview of my business performance,
so that I can make informed decisions quickly.

Acceptance Criteria:

Dashboard widgets:

Revenue this month/quarter/year
Pipeline value and conversion
Overdue payments
Recent activities
Task reminders


Customizable layout
Date range filters
Real-time updates
Mobile responsive design
Export to PDF option

### Story 6.2: Pipeline Analytics

As a business owner,
I want insights into my sales pipeline,
so that I can identify bottlenecks and opportunities.

Acceptance Criteria:

Pipeline metrics:

Conversion rates per stage
Average time in stage
Win/loss ratios
Pipeline velocity


Funnel visualization
Cohort analysis
Stage bottleneck identification
Trend analysis over time

### Story 6.3: Financial Analytics

As a business owner,
I want clear financial insights,
so that I understand my business profitability.

Acceptance Criteria:

Financial metrics:

Revenue by period
Outstanding invoices
Payment collection time
Revenue per customer
BTW collected


Comparison periods
Growth trends
Customer lifetime value
Payment method breakdowns

### Story 6.4: Customer Analytics

As a business owner,
I want to understand my customer base,
so that I can serve them better.

Acceptance Criteria:

Customer insights:

Top customers by revenue
Customer acquisition trends
Engagement scores
Retention metrics


Segmentation analysis
Geographic distribution
Customer journey analytics

### Story 6.5: Custom Reports

As a business owner,
I want to create custom reports,
so that I can track metrics specific to my business.

Acceptance Criteria:

Report builder interface
Metric selection and filtering
Visualization options:

Charts and graphs
Tables
KPI cards


Report scheduling
Email delivery via Resend
Report sharing options

## MVP Scope

### Core Features (Must Have)

Lead Pipeline Management: Visual pipeline with drag-drop, basic automation rules, contact import with KvK lookup
Dutch Quote System: Professional templates with company branding, PDF generation with proper formatting, quote versioning and tracking
iDEAL Payment Integration: Hosted payment pages, automatic payment status updates, payment reminder automation
Basic Email Automation: Quote follow-ups after X days, Payment thank you messages, Simple drip campaigns

### Out of Scope for MVP

WhatsApp Business API integration
Advanced workflow builder
White-label functionality
Native mobile apps (iOS/Android) - MVP uses responsive web only
Multi-language support (Dutch + English only)
Advanced analytics/reporting
Social media management
Calendar booking system

### MVP Success Criteria

100 trial signups in first month
30% trial-to-paid conversion
Core workflow (lead→quote→payment) completable in <10 minutes
Zero critical bugs in payment flow
95% uptime