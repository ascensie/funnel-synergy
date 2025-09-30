# Epic 1: Foundation & Core Infrastructure

## Epic Goal:

Establish project setup, authentication, and basic user management with Supabase integration. This foundation enables all future features while delivering immediate value through user onboarding and company profile management. All subsequent epics depend on this infrastructure.

## Story 1.1: Project Initialization & Setup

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

## Story 1.2: Supabase Integration & Database Schema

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

## Story 1.3: Authentication Flow Implementation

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

## Story 1.4: Company Profile & User Management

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

## Story 1.5: Basic Navigation & Layout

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
