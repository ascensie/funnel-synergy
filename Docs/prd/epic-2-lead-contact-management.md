# Epic 2: Lead & Contact Management

## Epic Goal:

Create a unified system for capturing, organizing, and managing leads from multiple sources. This epic delivers the core CRM functionality that enables users to never lose a lead again, with visual pipeline management and comprehensive contact profiles.

## Story 2.1: Contact Database Foundation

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

## Story 2.2: Lead Capture & Import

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

## Story 2.3: Visual Pipeline Management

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

## Story 2.4: Unified Communication Inbox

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

## Story 2.5: Contact Insights & Activity Tracking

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
