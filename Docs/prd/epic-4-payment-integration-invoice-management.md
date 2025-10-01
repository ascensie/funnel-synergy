# Epic 4: Payment Integration & Invoice Management

## Epic Goal

Integrate Dutch payment methods and create a seamless quote-to-cash flow. This epic enables businesses to get paid faster with automatic payment processing, professional invoices, and proper bookkeeping integration.

## Story 4.1: Payment Provider Integration

**As a** developer,
**I want** to integrate Mollie for Dutch payment methods,
**so that** customers can pay with iDEAL and other local methods.

### Acceptance Criteria

- Mollie account setup and API integration
- Payment methods enabled:
  - iDEAL (all Dutch banks)
  - Bancontact (Belgian customers)
  - Credit cards (Visa, Mastercard)
  - SEPA Direct Debit (recurring)
- Webhook handling for payment status
- Payment status synchronization
- Test mode for development
- Error handling and logging
- Payment method configuration per organization

## Story 4.2: Payment Page Creation

**As a** business owner,
**I want** branded payment pages for my quotes,
**so that** customers can pay immediately after acceptance.

### Acceptance Criteria

- Payment page generation from accepted quotes
- Company branding applied:
  - Logo and colors
  - Custom thank you message
- Payment amount from quote total
- Payment description in Dutch
- Mobile-responsive payment flow
- Multiple payment method selection
- Return URLs for success/failure
- Payment status real-time updates

## Story 4.3: Invoice Generation

**As a** business owner,
**I want** automatic invoice creation from paid quotes,
**so that** my administration is always complete.

### Acceptance Criteria

- Invoice data model with Dutch requirements:
  - Factuurnummer (sequential)
  - BTW breakdown
  - Payment terms
  - Company details
- Automatic invoice on payment
- Manual invoice creation option
- Invoice PDF generation
- Credit note functionality
- Invoice templates with branding
- Dutch legal requirements met

## Story 4.4: Payment Tracking & Reminders

**As a** business owner,
**I want** automated payment follow-ups,
**so that** I get paid on time without manual work.

### Acceptance Criteria

- Payment status tracking:
  - Awaiting payment
  - Partially paid
  - Paid
  - Overdue
- Automated reminder sequences:
  - Friendly reminder (7 days)
  - Second reminder (14 days)
  - Final notice (30 days)
- Reminder templates in Dutch
- Manual reminder sending
- Payment history per contact
- Overdue payment dashboard

## Story 4.5: Bookkeeping Integration

**As a** business owner,
**I want** to export data to my bookkeeping software,
**so that** my accountant has accurate information.

### Acceptance Criteria

- Export formats supported:
  - CSV with Dutch decimal notation
  - UBL format for e-invoicing
  - PDF bulk export
- Configurable export fields
- Date range selection
- Export history tracking
- Scheduled automatic exports
- Integration guides for:
  - Exact Online
  - Twinfield
  - Snelstart
