# Epic 5: Basic Automation & Communication

## Epic Goal

Implement time-saving automations that run the business while owners focus on their work. This epic delivers the "set it and forget it" functionality that makes Zenyu indispensable for busy entrepreneurs.

## Story 5.1: Email Automation Engine

**As a** business owner,
**I want** automated email sequences,
**so that** leads are nurtured without manual effort.

### Acceptance Criteria

- Automation trigger system:
  - Time-based (after X days)
  - Event-based (status change)
  - Date-based (birthdays, anniversaries)
- Email template builder with React Email
- Variable substitution in templates
- Automation workflow UI
- Test mode for automations
- Pause/resume functionality
- Analytics per automation

## Story 5.2: Quote Follow-up Automation

**As a** business owner,
**I want** automatic quote follow-ups,
**so that** no opportunity is lost due to lack of follow-up.

### Acceptance Criteria

- Default follow-up sequence:
  - 3 days: "Did you receive?"
  - 7 days: "Any questions?"
  - 14 days: "Special offer"
  - 30 days: "Final check"
- Customizable timing and messages
- Stop on quote acceptance
- Different sequences per quote type
- Follow-up analytics
- Manual override option

## Story 5.3: Lead Nurturing Workflows

**As a** business owner,
**I want** to nurture cold leads automatically,
**so that** they become warm prospects over time.

### Acceptance Criteria

- Lead scoring implementation
- Nurture campaign builder
- Content library for emails
- Segmentation rules
- Campaign performance tracking
- Unsubscribe handling
- GDPR compliance features

## Story 5.4: Task Automation

**As a** business owner,
**I want** routine tasks automated,
**so that** nothing falls through the cracks.

### Acceptance Criteria

- Task creation triggers:
  - New lead assigned
  - Quote sent
  - Payment overdue
  - Customer birthday
- Task assignment rules
- Due date calculations
- Task notification system
- Recurring task support
- Task templates

## Story 5.5: Review Management Automation

**As a** business owner,
**I want** to automatically request reviews from happy customers,
**so that** I build social proof.

### Acceptance Criteria

- Review request triggers:
  - X days after payment
  - After positive interaction
- Sentiment pre-check system
- Positive → Google/Facebook review
- Negative → Internal feedback form
- Review link generation
- Review monitoring dashboard
- Thank you automation for reviewers
