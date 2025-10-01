# Epic 3: Quote System & Document Generation

## Epic Goal

Build a professional quote creation system with beautiful templates, Dutch business formatting, and PDF generation. This epic enables users to create quotes that win deals, with proper Dutch formatting and company branding.

## Story 3.1: Quote Template System

**As a** business owner,
**I want** professional quote templates with my branding,
**so that** I can create beautiful quotes quickly.

### Acceptance Criteria

- Quote template data model:
  - Header/footer sections
  - Content blocks
  - Variable placeholders
  - Styling options
- Default Dutch quote template
- Template customization interface:
  - Logo upload to Supabase Storage
  - Color scheme selection
  - Font choices
  - Custom CSS option
- Template preview functionality
- Save multiple templates
- Template selection during quote creation

## Story 3.2: Quote Builder Interface

**As a** business owner,
**I want** an easy-to-use quote builder,
**so that** I can create detailed quotes without technical knowledge.

### Acceptance Criteria

- Multi-page quote support
- Drag-and-drop content blocks:
  - Rich text sections
  - Product/service tables
  - Images and media
  - Terms and conditions
- Variable insertion:
  - Contact details
  - Company information
  - Dynamic dates
  - Custom fields
- Real-time preview
- Auto-save functionality
- Dutch spell check integration

## Story 3.3: Product & Pricing Management

**As a** business owner,
**I want** to manage my products and services with pricing,
**so that** I can quickly add them to quotes.

### Acceptance Criteria

- Product/service database:
  - Name, description, price
  - BTW percentage
  - Units and quantities
  - Categories
- Product management interface
- Quick-add products to quotes
- Price calculations with:
  - Subtotals
  - BTW calculations (9%, 21%, 0%)
  - Discounts (percentage or fixed)
  - Total with Dutch formatting (€1.234,56)
- Optional prices and packages
- Recurring vs one-time pricing

## Story 3.4: Quote Finalization & Delivery

**As a** business owner,
**I want** to send professional quotes to customers,
**so that** they can review and accept them easily.

### Acceptance Criteria

- PDF generation with exact formatting
- Quote versioning system
- Unique quote numbers (format: Q-2024-0001)
- Multiple delivery options:
  - Email via Resend
  - Shareable link
  - PDF download
- Quote status tracking:
  - Draft
  - Sent
  - Viewed
  - Accepted/Rejected
  - Expired
- Expiry date settings
- View tracking with notifications

## Story 3.5: Quote Acceptance & Signatures

**As a** customer,
**I want** to review and accept quotes online,
**so that** I can quickly proceed with the service.

### Acceptance Criteria

- Hosted quote page with company branding
- Mobile-responsive quote viewing
- Accept/reject buttons
- Optional digital signature
- Terms acceptance checkbox
- Comments field for customer
- Automatic status update on acceptance
- Confirmation emails to both parties
- Accepted quote locks from editing
