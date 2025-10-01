# Epic 2: CRM Enhancement & Lead Management

## Epic Goal

Enhance Frappe CRM (already installed) with Dutch-specific features, KVK integration, and lead capture workflows. This epic customizes the proven Frappe CRM foundation to perfectly fit Dutch business requirements, enabling users to never lose a lead again.

## Dependencies

- Epic 1 completed (Frappe app created, CRM configured)
- Frappe CRM installed and accessible
- KVK API credentials obtained
- Organization multi-tenancy working

## Story 2.1: Frappe CRM Contact Enhancement

**As a** business owner,
**I want to** use Frappe CRM with Dutch business fields,
**so that** I can store complete company information including KVK data.

### Acceptance Criteria

- [ ] Frappe CRM Contact DocType extended with custom fields (already done in Epic 1.2):
  - KVK number with validation
  - BTW number
  - Company legal name
  - IBAN for payments
- [ ] Frappe CRM's built-in features leveraged:
  - Contact list view with search/filter
  - Contact detail page with 360° view
  - Tags and custom fields
  - Activity timeline
- [ ] Dutch phone number formatting (+31 6 12345678)
- [ ] Contact import/export functionality
- [ ] Duplicate detection on KVK number
- [ ] Contact ownership by user/team

### Technical Notes

Frappe CRM provides excellent contact management out of the box. We extend it with:

```python
# KVK validation function
import re

def validate_kvk_number(kvk):
    """Validate Dutch KVK number (8 digits)"""
    if not re.match(r'^\d{8}$', kvk):
        frappe.throw("KVK nummer moet 8 cijfers zijn")

    # Check for duplicate
    existing = frappe.db.exists('Contact', {
        'kvk_number': kvk,
        'name': ['!=', self.name]
    })

    if existing:
        frappe.throw(f"KVK nummer {kvk} is al in gebruik")

# Dutch phone formatting
def format_dutch_phone(phone):
    """Format: +31 6 12345678"""
    # Remove spaces and dashes
    clean = re.sub(r'[\s\-]', '', phone)

    # Add country code if missing
    if not clean.startswith('+'):
        if clean.startswith('06'):
            clean = '+31' + clean[1:]
        elif clean.startswith('6'):
            clean = '+31' + clean

    return clean
```

### Definition of Done

- Custom fields visible and functional in CRM
- KVK validation prevents duplicates
- Phone numbers formatted consistently
- Contact list shows all relevant data

---

## Story 2.2: Lead Capture & Import

**As a** business owner,
**I want to** import existing contacts and capture new leads,
**so that** I can populate my database quickly.

### Acceptance Criteria

- [ ] CSV/Excel import functionality
- [ ] Column mapping interface in Dutch
- [ ] KvK number validation during import
- [ ] Duplicate detection and merge options
- [ ] Web form creation for lead capture
- [ ] Form embedding instructions
- [ ] Lead source automatically tagged
- [ ] Import progress indicator
- [ ] Error handling with clear Dutch messages

### Technical Notes

Frappe provides data import functionality - we customize for Dutch needs:

```python
# Custom import template
from frappe.core.doctype.data_import.data_import import DataImport

@frappe.whitelist()
def import_contacts_with_kvk(file_path):
    """Import contacts with KVK enrichment"""
    data = frappe.get_doc({
        'doctype': 'Data Import',
        'reference_doctype': 'Contact',
        'import_file': file_path
    })

    # Process each row
    for row in data.get_data():
        if row.get('kvk_number'):
            # Enrich from KVK API
            kvk_data = fetch_kvk_data(row['kvk_number'])
            row.update(kvk_data)

    data.start_import()
```

### Web Forms for Lead Capture

```python
# Create web form
web_form = frappe.get_doc({
    'doctype': 'Web Form',
    'title': 'Contact Formulier',
    'doc_type': 'Contact',
    'is_standard': 0,
    'published': 1,
    'fields': [
        {'fieldname': 'first_name', 'label': 'Voornaam', 'reqd': 1},
        {'fieldname': 'last_name', 'label': 'Achternaam'},
        {'fieldname': 'email_id', 'label': 'E-mail', 'reqd': 1},
        {'fieldname': 'phone', 'label': 'Telefoon'},
        {'fieldname': 'company_name', 'label': 'Bedrijfsnaam'},
        {'fieldname': 'kvk_number', 'label': 'KVK Nummer'},
        {'fieldname': 'source', 'hidden': 1, 'default': 'Website'}
    ],
    'success_message': 'Bedankt! We nemen zo snel mogelijk contact op.'
})
web_form.insert()
```

### Definition of Done

- Contacts successfully imported from CSV
- Web form captures leads with proper validation
- KVK enrichment works during import
- Duplicates are detected and handled

---

## Story 2.3: Visual Pipeline Management

**As a** business owner,
**I want to** see and manage my leads in a visual pipeline,
**so that** I can track progress from lead to customer.

### Acceptance Criteria

- [ ] Kanban-style pipeline view (Frappe CRM built-in)
- [ ] Default stages in Dutch:
  - Nieuw Lead
  - Contact Gemaakt
  - Offerte Verstuurd
  - In Onderhandeling
  - Gewonnen / Verloren
- [ ] Drag-and-drop between stages
- [ ] Custom pipeline stages configuration
- [ ] Lead cards show key information
- [ ] Quick actions on hover (email, call, note)
- [ ] Pipeline filters and search
- [ ] Real-time updates

### Technical Notes

Frappe CRM includes excellent kanban views. We configure stages:

```python
# Configure CRM Deal stages
stages = [
    {'stage_name': 'Nieuw Lead', 'probability': 10},
    {'stage_name': 'Contact Gemaakt', 'probability': 25},
    {'stage_name': 'Offerte Verstuurd', 'probability': 50},
    {'stage_name': 'In Onderhandeling', 'probability': 75},
    {'stage_name': 'Gewonnen', 'probability': 100},
    {'stage_name': 'Verloren', 'probability': 0}
]

for stage in stages:
    if not frappe.db.exists('CRM Deal Stage', stage['stage_name']):
        frappe.get_doc({
            'doctype': 'CRM Deal Stage',
            **stage
        }).insert()
```

### Definition of Done

- Pipeline displays all deals in Dutch stages
- Drag-and-drop works smoothly
- Quick actions accessible from cards
- Filters and search functional

---

## Story 2.4: Unified Communication Inbox

**As a** business owner,
**I want to** see all communications with a contact in one place,
**so that** I have complete context for every interaction.

### Acceptance Criteria

- [ ] Email integration setup (IMAP/SMTP)
- [ ] Email sync with contact matching
- [ ] Unified timeline view per contact:
  - Emails sent/received
  - Notes and activities
  - Status changes
  - Future: WhatsApp, social
- [ ] Manual note addition
- [ ] Activity logging (calls, meetings)
- [ ] Email composition from contact page
- [ ] Communication history search

### Technical Notes

Frappe provides email integration - we configure for Dutch business:

```python
# Email account setup
email_account = frappe.get_doc({
    'doctype': 'Email Account',
    'email_id': 'info@bedrijf.nl',
    'email_account_name': 'Bedrijf Email',
    'enable_incoming': 1,
    'enable_outgoing': 1,
    'smtp_server': 'smtp.transip.nl',
    'smtp_port': 587,
    'use_tls': 1,
    'enable_auto_reply': 1,
    'signature': 'Met vriendelijke groet,\n\nBedrijfsnaam'
})
email_account.insert()

# Link emails to contacts automatically
@frappe.whitelist()
def link_email_to_contact(email_address):
    """Find and link email to contact"""
    contact = frappe.get_value('Contact', {'email_id': email_address})
    return contact
```

### Definition of Done

- Emails sync from inbox
- Timeline shows all interactions
- Notes and activities logged
- Email composition works

---

## Story 2.5: Contact Insights & Activity Tracking

**As a** business owner,
**I want to** see contact engagement and value,
**so that** I can prioritize my efforts.

### Acceptance Criteria

- [ ] Activity tracking implementation:
  - Email opens (via tracking pixel)
  - Website visits (with tracking pixel)
  - Document views (quote PDFs)
- [ ] Contact insights dashboard:
  - Total revenue per contact
  - Last interaction date
  - Engagement score
  - Deal stage history
- [ ] Upcoming tasks/reminders per contact
- [ ] Contact timeline with all activities
- [ ] Revenue field with Dutch currency formatting (€1.234,56)

### Technical Notes

```python
# Add revenue tracking to Contact
@frappe.whitelist()
def calculate_contact_revenue(contact_name):
    """Calculate total revenue for contact"""
    revenue = frappe.db.sql("""
        SELECT SUM(total_incl_btw)
        FROM `tabInvoice`
        WHERE customer = %s
        AND payment_status = 'Paid'
    """, contact_name)[0][0] or 0

    # Update contact
    frappe.db.set_value('Contact', contact_name, 'total_revenue', revenue)

    return format_dutch_currency(revenue)

# Track email opens
@frappe.whitelist(allow_guest=True)
def track_email_open(email_id):
    """Track when contact opens email"""
    frappe.get_doc({
        'doctype': 'CRM Activity',
        'activity_type': 'Email Opened',
        'reference_doctype': 'Email',
        'reference_name': email_id,
        'activity_date': frappe.utils.now()
    }).insert(ignore_permissions=True)
```

### Definition of Done

- Revenue calculated and displayed correctly
- Engagement tracking captures activities
- Insights dashboard shows relevant metrics
- Timeline includes all tracked events

---

## Epic Success Criteria

- [ ] Frappe CRM fully configured for Dutch market
- [ ] Contact import and lead capture working
- [ ] Pipeline view functional with Dutch stages
- [ ] Communication inbox syncing emails
- [ ] Activity tracking and insights operational
- [ ] Zero data loss during import
- [ ] All acceptance criteria met across stories

## Timeline

**Estimated Duration:** 2-3 weeks

- Week 1: Stories 2.1, 2.2 (Contact enhancement, import)
- Week 2: Story 2.3 (Pipeline management)
- Week 3: Stories 2.4, 2.5 (Communication, insights)

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|-----------|
| Email sync reliability | High | Test with multiple providers, implement retry logic |
| Large import data crashes | Medium | Batch processing, progress indicators |
| KVK API downtime | Medium | Cache data, graceful degradation |
| Pipeline performance with 1000+ deals | Medium | Implement pagination, optimize queries |

## References

- [Frappe CRM Documentation](https://github.com/frappe/crm)
- [Frappe Email Integration](https://frappeframework.com/docs/user/en/guides/integration/email)
- [Frappe Web Forms](https://frappeframework.com/docs/user/en/desk/webforms)
- [KVK API Documentation](https://developers.kvk.nl/)
