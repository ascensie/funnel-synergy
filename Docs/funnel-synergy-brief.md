# Project Brief: Funnel Synergy

**Project Name:** Funnel Synergy
**Project Type:** All-in-One Business Management Platform
**Target Market:** Dutch SMBs & ZZP'ers (Benelux expansion planned)
**Current Status:** Foundation Phase - Frappe CRM, ERPNext, and Builder installed
**Document Version:** 1.0
**Last Updated:** October 1, 2025

---

## 1. Executive Summary

Funnel Synergy is an integrated business management platform specifically designed for the Dutch and Benelux markets, positioning itself as the local alternative to international tools like GoHighLevel. Built on the open-source Frappe Framework 15.x, the platform consolidates the complete business workflow—from lead capture through CRM, quote generation, payment processing, marketing automation, to customer support—into one cohesive system optimized for Dutch business requirements.

### Current Foundation

The project has already established its technical foundation with:
- **Frappe CRM** - Replacing custom-built CRM with enterprise-grade solution
- **ERPNext** - Providing operational backbone for business processes
- **Frappe Builder** - Enabling custom page and app development

### What We're Building

Funnel Synergy extends this foundation by:
1. **Custom Dutch Accounting Module** - Built natively in Frappe Framework with proper Dutch formatting (€1.234,56), BTW compliance, and iDEAL/Bancontact integration
2. **Integrated Tool Ecosystem** - Seamless integration of Cal.com (scheduling), Listmonk (email marketing), Postiz (social media), Plane (project management), Budibase (low-code automation), and Yoopta (content editor)
3. **Frappe Ecosystem Expansion** - Leveraging Frappe Drive (file storage), Helpdesk (support), LMS (courses), Payments (processing), Webshop (e-commerce), and Chat (communication)
4. **Dutch Market Optimization** - KVK (Chamber of Commerce) API integration, Dutch payment methods, BTW reporting, and export to Dutch bookkeeping software

### Development Roadmap

- **Phase 1 (Months 1-3):** Core foundation with CRM, custom accounting, and Cal.com integration
- **Phase 2 (Months 4-6):** Marketing automation with Listmonk and Postiz
- **Phase 3 (Months 7-9):** E-commerce with Frappe Webshop and payment processing
- **Phase 4 (Months 10-12):** Advanced features including LMS, Helpdesk, and Budibase workflows

---

## 2. Problem Statement

### Current Market Pain Points

Dutch small businesses and ZZP'ers (freelancers) currently lose 20-30% of potential revenue due to fragmented tools and inefficient workflows. The typical Dutch entrepreneur juggles:

- **Mailchimp** for email marketing
- **Calendly** for appointment scheduling
- **MoneyBird** or **Exact Online** for invoicing
- **Excel spreadsheets** for lead tracking
- **WhatsApp** for customer communication
- **Dropbox** for file sharing
- Multiple other disconnected tools

This fragmentation leads to:
- **Lost leads** - 40% of inbound leads never receive follow-up
- **Delayed payments** - Average payment collection time of 45+ days
- **Manual data entry** - 40+ hours monthly copying data between systems
- **Poor customer experience** - Inconsistent communication and missed appointments
- **Limited growth** - Too much time on admin, not enough on business development

### Why International Solutions Fail

Tools like GoHighLevel have gained popularity internationally but consistently fail Dutch businesses due to:

**1. Incorrect Dutch Formatting**
- Wrong number format: €1,000.50 instead of €1.234,56
- Wrong date format: MM/DD/YYYY instead of DD-MM-YYYY
- No proper BTW (VAT) rate handling (0%, 9%, 21%)

**2. Missing Local Payment Methods**
- No iDEAL integration (used by 65% of Dutch online purchases)
- No Bancontact support (essential for Belgian market)
- Credit card focus (rarely used for B2B in Netherlands)

**3. No Dutch Bookkeeping Integration**
- Cannot export to Exact Online, Twinfield, or Snelstart
- No BTW declaration reports
- Missing Belastingdienst (Tax Authority) compliance features

**4. Overwhelming Complexity**
- Built for large marketing agencies, not small businesses
- Requires technical expertise to configure
- Dutch entrepreneurs want simplicity: "rust in je onderneming" (peace in your business)

**5. No Local Support**
- Documentation only in English
- Support hours don't align with CET timezone
- No understanding of Dutch business culture and requirements

### Market Opportunity

- **Target Market Size:** 1.2 million ZZP'ers + 800,000 SMBs in Netherlands
- **Current Tool Spending:** €150-400/month across fragmented solutions
- **Serviceable Market:** 100,000 businesses actively seeking integrated solution
- **Competition:** Mostly single-purpose Dutch tools (MoneyBird, Afas, Teamleader)
- **Urgency:** COVID accelerated digital transformation; businesses seeking efficiency

---

## 3. Proposed Solution

Funnel Synergy provides an **all-in-one platform built on Frappe Framework** that brings "rust in je onderneming" through deep integration, Dutch optimization, and intelligent automation.

### Core Platform: Frappe Framework Foundation

**Why Frappe Framework?**
- **Full-stack Python framework** - Robust, mature, enterprise-tested
- **Built-in multi-tenancy** - Row-level security, organization isolation
- **Rich DocType system** - Flexible data modeling without complex ORMs
- **Powerful API layer** - RESTful + webhooks for integrations
- **Active open-source community** - Regular updates, extensive documentation

### Solution Architecture

#### Tier 1: Frappe Native Modules (Already Installed or Available)

**Frappe CRM** ✅ *Installed*
- Contact and company management
- Deal pipeline with drag-drop
- Activity tracking and notes
- KVK enrichment integration
- Dutch phone number validation

**ERPNext** ✅ *Installed* (Limited scope)
- Basic inventory management
- Purchase order handling
- Supplier management
- *Note: Not using full ERP features - custom accounting module preferred*

**Frappe Builder** ✅ *Installed*
- Custom page builder
- Landing page creation
- Internal tool development
- Customer portal customization

**Frappe Drive** 🔄 *To Install*
- Document storage and versioning
- Client file sharing
- Quote and invoice attachment storage
- Integration with email and CRM

**Frappe Helpdesk** 🔄 *To Install*
- Support ticket management
- Customer self-service portal
- SLA tracking
- Integration with CRM for complete customer view

**Frappe LMS** 🔄 *To Install*
- Online course platform
- Client training and onboarding
- Video hosting and progress tracking
- Certificate generation

**Frappe Payments** 🔄 *To Install*
- Payment gateway integration (Mollie for iDEAL/Bancontact)
- Payment link generation
- Subscription management
- Payment tracking and reconciliation

**Frappe Webshop** 🔄 *To Install*
- Product catalog
- Shopping cart
- Order management
- Integration with accounting module

**Frappe Chat** 🔄 *To Install*
- Real-time chat widget
- Team collaboration
- Customer messaging
- Integration with Helpdesk

#### Tier 2: Custom Frappe Module

**Custom Dutch Accounting Module** 🏗️ *Development Required*

*Why custom instead of ERPNext or Frappe Books?*
- **ERPNext:** Too complex, designed for manufacturing/distribution
- **Frappe Books:** Standalone Electron desktop app, not Frappe Framework-based
- **Custom Solution:** Perfectly tailored for Dutch SMB needs

**Core DocTypes:**

```python
# Quote DocType
{
    "doctype": "Quote",
    "fields": [
        {"fieldname": "quote_number", "fieldtype": "Data",
         "autoname": "format:OFF-{YYYY}-{#####}"},  # OFF-2025-00001
        {"fieldname": "customer", "fieldtype": "Link", "options": "Contact"},
        {"fieldname": "customer_kvk", "fieldtype": "Data", "read_only": 1},
        {"fieldname": "customer_company", "fieldtype": "Data"},
        {"fieldname": "quote_date", "fieldtype": "Date", "default": "Today"},
        {"fieldname": "valid_until", "fieldtype": "Date"},
        {"fieldname": "items", "fieldtype": "Table", "options": "Quote Item"},
        {"fieldname": "subtotal_excl_btw", "fieldtype": "Currency", "currency": "EUR"},
        {"fieldname": "btw_21_amount", "fieldtype": "Currency"},
        {"fieldname": "btw_9_amount", "fieldtype": "Currency"},
        {"fieldname": "total_incl_btw", "fieldtype": "Currency"},
        {"fieldname": "status", "fieldtype": "Select",
         "options": "Draft\nSent\nViewed\nAccepted\nRejected\nExpired"},
        {"fieldname": "pdf_file", "fieldtype": "Attach"},
        {"fieldname": "email_sent", "fieldtype": "Datetime"},
        {"fieldname": "viewed_at", "fieldtype": "Datetime"},
        {"fieldname": "accepted_at", "fieldtype": "Datetime"},
        {"fieldname": "payment_terms", "fieldtype": "Select",
         "options": "Immediately\n14 days\n30 days\n60 days"}
    ]
}

# Invoice DocType
{
    "doctype": "Invoice",
    "fields": [
        {"fieldname": "invoice_number", "fieldtype": "Data",
         "autoname": "format:F-{YYYY}-{#####}"},  # F-2025-00001
        {"fieldname": "customer", "fieldtype": "Link", "options": "Contact"},
        {"fieldname": "quote", "fieldtype": "Link", "options": "Quote"},
        {"fieldname": "invoice_date", "fieldtype": "Date", "default": "Today"},
        {"fieldname": "due_date", "fieldtype": "Date"},
        {"fieldname": "payment_method", "fieldtype": "Select",
         "options": "iDEAL\nBancontact\nBank Transfer\nCash"},
        {"fieldname": "ideal_payment_link", "fieldtype": "Data"},
        {"fieldname": "payment_status", "fieldtype": "Select",
         "options": "Unpaid\nPartially Paid\nPaid\nOverdue"},
        {"fieldname": "paid_amount", "fieldtype": "Currency"},
        {"fieldname": "paid_date", "fieldtype": "Date"},
        {"fieldname": "reminders_sent", "fieldtype": "Int", "default": 0},
        {"fieldname": "last_reminder_date", "fieldtype": "Date"}
    ]
}

# Payment Entry DocType
{
    "doctype": "Payment Entry",
    "fields": [
        {"fieldname": "payment_id", "fieldtype": "Data"},
        {"fieldname": "invoice", "fieldtype": "Link", "options": "Invoice"},
        {"fieldname": "amount", "fieldtype": "Currency"},
        {"fieldname": "payment_method", "fieldtype": "Select"},
        {"fieldname": "transaction_id", "fieldtype": "Data"},
        {"fieldname": "mollie_payment_id", "fieldtype": "Data"},
        {"fieldname": "payment_date", "fieldtype": "Datetime"},
        {"fieldname": "reconciled", "fieldtype": "Check", "default": 0}
    ]
}

# BTW Report DocType (VAT Declaration)
{
    "doctype": "BTW Report",
    "fields": [
        {"fieldname": "period", "fieldtype": "Data"},  # Q1-2025
        {"fieldname": "start_date", "fieldtype": "Date"},
        {"fieldname": "end_date", "fieldtype": "Date"},
        {"fieldname": "total_revenue_21", "fieldtype": "Currency"},
        {"fieldname": "btw_collected_21", "fieldtype": "Currency"},
        {"fieldname": "total_revenue_9", "fieldtype": "Currency"},
        {"fieldname": "btw_collected_9", "fieldtype": "Currency"},
        {"fieldname": "total_revenue_0", "fieldtype": "Currency"},
        {"fieldname": "btw_to_pay", "fieldtype": "Currency"},
        {"fieldname": "export_file", "fieldtype": "Attach"}
    ]
}
```

**Key Functions:**

```python
# Dutch Number Formatting
def format_dutch_currency(amount):
    """Format: €1.234,56"""
    formatted = "€{:,.2f}".format(amount)
    return formatted.replace(",", "X").replace(".", ",").replace("X", ".")

def generate_dutch_invoice_number(company_prefix="F"):
    """Format: F-2025-00001"""
    year = frappe.utils.now_datetime().year
    last_invoice = frappe.db.sql("""
        SELECT MAX(CAST(SUBSTRING_INDEX(invoice_number, '-', -1) AS UNSIGNED))
        FROM `tabInvoice`
        WHERE invoice_number LIKE %s
    """, f"{company_prefix}-{year}-%")

    next_number = (last_invoice[0][0] or 0) + 1
    return f"{company_prefix}-{year}-{next_number:05d}"

# Quote to Invoice Conversion
@frappe.whitelist()
def convert_quote_to_invoice(quote_name):
    """Convert accepted quote to invoice"""
    quote = frappe.get_doc("Quote", quote_name)

    if quote.status != "Accepted":
        frappe.throw("Only accepted quotes can be converted to invoices")

    # Create invoice
    invoice = frappe.get_doc({
        "doctype": "Invoice",
        "customer": quote.customer,
        "quote": quote.name,
        "invoice_date": frappe.utils.today(),
        "due_date": frappe.utils.add_days(frappe.utils.today(),
                                          get_payment_days(quote.payment_terms)),
        "items": quote.items,
        "subtotal_excl_btw": quote.subtotal_excl_btw,
        "btw_21_amount": quote.btw_21_amount,
        "btw_9_amount": quote.btw_9_amount,
        "total_incl_btw": quote.total_incl_btw,
        "payment_status": "Unpaid"
    })

    invoice.insert()

    # Generate iDEAL payment link if selected
    if invoice.payment_method == "iDEAL":
        invoice.ideal_payment_link = create_mollie_payment(invoice)
        invoice.save()

    return invoice.name
```

**Development Timeline:** 2-3 months for MVP accounting features

#### Tier 3: External Tool Integrations

**Cal.com** 🔄 *Calendly Alternative*
- Open-source scheduling platform
- Self-hosted option for data sovereignty
- **Integration Points:**
  - Webhook: New booking → Create CRM contact + activity
  - Sync calendars bidirectionally
  - Embed booking pages in Frappe Builder landing pages
  - Auto-send quote after discovery call

**Integration Code:**
```javascript
// frappe-bench/apps/funnel_synergy/funnel_synergy/integrations/calcom.py

@frappe.whitelist(allow_guest=True)
async def handle_calcom_webhook(booking_data):
    """Handle Cal.com booking webhook"""

    # Validate webhook signature
    if not validate_calcom_signature(frappe.request.headers):
        frappe.throw("Invalid webhook signature")

    booking = frappe._dict(booking_data)

    # Check if contact exists
    contact = frappe.db.get_value('Contact',
        {'email_id': booking.attendees[0].email}, 'name')

    if not contact:
        # Create new contact in CRM
        contact_doc = frappe.get_doc({
            'doctype': 'Contact',
            'first_name': booking.attendees[0].name.split(' ')[0],
            'last_name': ' '.join(booking.attendees[0].name.split(' ')[1:]),
            'email_id': booking.attendees[0].email,
            'phone': booking.attendees[0].phone,
            'source': 'Cal.com Booking',
            'stage': 'Discovery Call Scheduled'
        })

        # KVK enrichment if provided
        if booking.responses and booking.responses.kvk_number:
            kvk_data = fetch_kvk_data(booking.responses.kvk_number)
            contact_doc.company_name = kvk_data.get('company_name')
            contact_doc.kvk_number = booking.responses.kvk_number

        contact_doc.insert(ignore_permissions=True)
        contact = contact_doc.name

    # Create CRM activity
    activity = frappe.get_doc({
        'doctype': 'CRM Activity',
        'contact': contact,
        'activity_type': 'Meeting',
        'title': f"Discovery Call - {booking.title}",
        'scheduled_on': booking.startTime,
        'duration': (booking.endTime - booking.startTime) / 60,  # minutes
        'location': booking.location,
        'calcom_event_id': booking.uid,
        'status': 'Scheduled'
    })

    activity.insert(ignore_permissions=True)

    # Send confirmation email with Dutch template
    send_booking_confirmation_email(contact, activity)

    return {"status": "success", "contact": contact, "activity": activity.name}
```

**Listmonk** 🔄 *Email Marketing*
- Open-source newsletter/email platform
- Self-hosted with full data control
- **Integration Points:**
  - Sync CRM contacts to Listmonk subscriber lists
  - Trigger campaigns based on CRM events (quote sent, payment received)
  - Track opens/clicks back to CRM contact
  - Segment contacts by CRM stage

**Postiz** 🔄 *Social Media Management*
- Social media scheduling and publishing
- Multi-platform support
- **Integration Points:**
  - Schedule posts from Frappe interface
  - Track engagement metrics
  - Generate social content from blog posts
  - Customer success stories from CRM

**Plane** 🔄 *Project Management*
- Open-source Jira alternative
- **Integration Points:**
  - Create project automatically when quote accepted
  - Link tasks to CRM deals
  - Track delivery milestones
  - Customer portal for project visibility

**Budibase** 🔄 *Low-Code Automation*
- Build custom internal tools and workflows
- **Integration Points:**
  - Connect to MariaDB via REST API wrapper (Budibase prefers PostgreSQL)
  - Build custom dashboards for clients
  - Create approval workflows
  - Client self-service portals
- **Value:** Empowers customers to build their own automations

**Yoopta Editor** 🔄 *Content Creation*
- Modern block-based editor
- **Integration Points:**
  - Blog post creation in Frappe Builder
  - Quote descriptions and terms
  - Email template creation
  - Knowledge base articles

**Listmonk** 🔄 *Email Marketing*
- Newsletter management
- Email campaigns
- **Integration Points:**
  - CRM contact sync
  - Automated drip campaigns
  - Email tracking

### Dutch Market Customizations

**KVK (Chamber of Commerce) Integration**
- Validate KVK numbers (8 digits)
- Auto-fill company details from KVK API
- Display company status and trade names
- Link to official KVK profile

**iDEAL Payment Integration (via Mollie)**
```python
import mollie

def create_mollie_payment(invoice):
    """Create iDEAL payment link"""
    mollie_client = mollie.Client()
    mollie_client.set_api_key(frappe.conf.mollie_api_key)

    payment = mollie_client.payments.create({
        'amount': {
            'currency': 'EUR',
            'value': format_mollie_amount(invoice.total_incl_btw)
        },
        'description': f'Factuur {invoice.invoice_number}',
        'redirectUrl': f'{frappe.utils.get_url()}/payment-success',
        'webhookUrl': f'{frappe.utils.get_url()}/api/method/funnel_synergy.integrations.mollie.webhook',
        'method': 'ideal',
        'metadata': {
            'invoice_id': invoice.name
        }
    })

    return payment.checkout_url

@frappe.whitelist(allow_guest=True)
def mollie_webhook():
    """Handle Mollie payment webhook"""
    payment_id = frappe.request.json.get('id')

    mollie_client = mollie.Client()
    mollie_client.set_api_key(frappe.conf.mollie_api_key)
    payment = mollie_client.payments.get(payment_id)

    if payment.is_paid():
        invoice_id = payment.metadata['invoice_id']
        invoice = frappe.get_doc('Invoice', invoice_id)

        # Create payment entry
        payment_entry = frappe.get_doc({
            'doctype': 'Payment Entry',
            'invoice': invoice.name,
            'amount': float(payment.amount['value']),
            'payment_method': payment.method.upper(),
            'mollie_payment_id': payment.id,
            'transaction_id': payment.id,
            'payment_date': payment.paid_at,
            'reconciled': 1
        })
        payment_entry.insert()

        # Update invoice status
        invoice.payment_status = 'Paid'
        invoice.paid_amount = invoice.total_incl_btw
        invoice.paid_date = frappe.utils.today()
        invoice.save()

        # Update CRM deal value
        if invoice.quote:
            quote = frappe.get_doc('Quote', invoice.quote)
            if quote.crm_deal:
                update_crm_deal_revenue(quote.crm_deal, invoice.total_incl_btw)

        # Send thank you email
        send_payment_thank_you_email(invoice)
```

**BTW (VAT) Compliance**
- Automatic BTW calculation (21%, 9%, 0%)
- Quarterly BTW reports
- Export to Belastingdienst format
- Reverse charge for EU B2B

**Export to Dutch Bookkeeping Software**
- Exact Online API integration
- Twinfield export format
- Snelstart import files
- TriFact365 for receipt scanning

---

## 4. Target Users

### Primary User Segment: Dutch SMBs (10-50 employees)

**Profile:**
- **Industry:** Professional services (consultancy, agencies, coaching)
- **Revenue:** €250K - €5M annually
- **Team Size:** 10-50 employees
- **Tech Savvy:** Moderate - comfortable with SaaS tools
- **Current Pain:** Managing 8-12 different tools monthly
- **Budget:** €200-500/month for business software

**Characteristics:**
- Want to scale but bogged down by admin
- Need professional image (branded quotes, timely follow-up)
- Value reliability over cutting-edge features
- Prefer Dutch support and Dutch interface
- Compliance-conscious (BTW, privacy, bookkeeping)

**Jobs to Be Done:**
- "I need to capture every lead and never let one fall through the cracks"
- "I want to send professional quotes in 5 minutes, not 30"
- "I need to get paid faster - waiting 60+ days is killing cash flow"
- "I want one system where I can see the full customer journey"
- "I need to automate follow-ups so I can focus on delivery"

**Success Metrics:**
- Reduce quote creation time by 75% (from 30 to 7 minutes)
- Increase quote acceptance rate by 20%
- Reduce average payment time from 45 to 21 days
- Save 15+ hours weekly on administrative tasks
- Close 30% more deals through better follow-up

**Pricing Tier:** €199/month (SMB Plan)

### Secondary User Segment: ZZP'ers (Solo Entrepreneurs)

**Profile:**
- **Industry:** Freelance (design, development, consulting, coaching)
- **Revenue:** €30K - €150K annually
- **Team Size:** Solo or 1-2 contractors
- **Tech Savvy:** High - comfortable with tech tools
- **Current Pain:** Wearing too many hats, no time for admin
- **Budget:** €50-150/month for tools

**Characteristics:**
- Highly independent, DIY mindset
- Need simple, fast, efficient tools
- Budget-conscious but willing to pay for time savings
- Want professional image despite being solo
- Value automation and self-service

**Jobs to Be Done:**
- "I need to look like a professional company, not a bedroom operation"
- "I want to spend time on billable work, not invoicing"
- "I need to get paid immediately after delivering work"
- "I want to automate repetitive tasks (follow-ups, reminders)"
- "I need basic bookkeeping that works with my accountant"

**Success Metrics:**
- Save 10+ hours monthly on invoicing and admin
- Get paid within 14 days instead of 30+
- Increase client retention through better communication
- Professional image increases hourly rate by 15-20%
- Stress reduction from having "everything in one place"

**Pricing Tier:** €79/month (ZZP Plan)

### Tertiary User Segment: Digital Marketing Agencies

**Profile:**
- **Industry:** Digital marketing, advertising, web agencies
- **Revenue:** €500K - €5M annually
- **Team Size:** 5-30 employees
- **Tech Savvy:** Very high - early adopters
- **Current Pain:** Managing multiple client campaigns across tools
- **Budget:** €500-2000/month for agency tools

**Characteristics:**
- Need multi-client management
- Want white-label capabilities
- Require advanced automation and workflows
- High volume of leads and campaigns
- Need detailed reporting for clients

**Jobs to Be Done:**
- "I need to manage 20+ client campaigns in one dashboard"
- "I want to white-label the platform for my clients"
- "I need to automate client reporting"
- "I want to upsell clients on additional services"
- "I need to track team performance and client profitability"

**Success Metrics:**
- Manage 50% more clients with same team
- Reduce client onboarding time by 60%
- Increase client retention through better visibility
- Upsell revenue increase of 30% through bundled services
- Team efficiency gains of 20+ hours weekly

**Pricing Tier:** €499+/month (Agency Plan) - scales with client count

---

## 5. Goals & Success Metrics

### Business Objectives (12-Month Horizon)

**Customer Acquisition:**
- **500 paying customers** by month 12
  - 350 SMBs (€199/mo) = €69,650/mo
  - 120 ZZP'ers (€79/mo) = €9,480/mo
  - 30 Agencies (€499/mo avg) = €14,970/mo
  - **Total MRR:** €94,100/mo (~€100K MRR target)

**Revenue Milestones:**
- Month 3: €10K MRR (50 customers)
- Month 6: €35K MRR (175 customers)
- Month 9: €60K MRR (300 customers)
- Month 12: €100K MRR (500 customers)

**Market Position:**
- Establish Funnel Synergy as #1 "Dutch GoHighLevel alternative"
- Capture 5% of early adopter market (5,000 potential customers)
- Build brand recognition in Dutch SMB community

**Customer Success:**
- Achieve <5% monthly churn rate
- Net Promoter Score (NPS) >50
- 70%+ customers report saving 10+ hours weekly
- 80%+ customers report faster payment collection

### User Success Metrics

**Lead Management:**
- 90% of leads captured (vs 60% industry average)
- Average response time <2 hours (vs 24+ hours typical)
- 40% increase in lead-to-customer conversion rate
- Zero leads lost due to manual process failure

**Quote & Payment Workflow:**
- Quote creation time: <10 minutes (vs 30+ typical)
- Quote acceptance rate: 45% (vs 30% typical)
- Average payment time: 21 days (vs 45+ typical)
- 95% of invoices paid without manual follow-up

**Time Savings:**
- 15+ hours weekly saved on administrative tasks (SMBs)
- 10+ hours monthly saved on invoicing (ZZP'ers)
- 80% reduction in manual data entry
- 50% faster customer onboarding

**Customer Satisfaction:**
- 90% of customers rate platform as "easy to use"
- 85% would recommend to a peer
- 70% use 5+ integrated features regularly
- 60% report it as "essential" business tool

### Key Performance Indicators (KPIs)

**Activation & Adoption:**
- **Trial Signup Rate:** 1,000+ trials in first month
- **Trial-to-Paid Conversion:** 30% within 14-day trial
- **Time to First Value:** <24 hours (send first quote or capture first lead)
- **Feature Adoption:** 70% of users active on 3+ core features by day 30

**Engagement & Retention:**
- **Daily Active Users (DAU):** 60% of customer base
- **Weekly Active Users (WAU):** 85% of customer base
- **Monthly Churn Rate:** <5% (industry: 5-7%)
- **Customer Lifetime Value (LTV):** €2,400+ (20 months average)

**Product Performance:**
- **Uptime:** 99.5%+ (max 3.6 hours downtime monthly)
- **Page Load Time:** <2 seconds for core workflows
- **Zero Critical Bugs** in payment processing flow
- **Support Response Time:** <4 hours during business hours (CET)

**Growth Metrics:**
- **Customer Acquisition Cost (CAC):** <€150 (target LTV:CAC ratio of 16:1)
- **Organic Growth Rate:** 20% MoM from referrals by month 6
- **Expansion Revenue:** 15% of MRR from upsells/add-ons
- **Viral Coefficient:** 0.3 (every 10 customers bring 3 more)

### Success Milestones

**Month 3:**
- ✅ Core workflow functional: Lead → Quote → Payment
- ✅ 50 paying customers
- ✅ <10% trial-to-paid churn
- ✅ Zero critical bugs in accounting module

**Month 6:**
- ✅ All Frappe modules integrated (Drive, Helpdesk, LMS, Payments, Webshop, Chat)
- ✅ Cal.com and Listmonk integrations live
- ✅ 175 paying customers
- ✅ NPS >40

**Month 9:**
- ✅ Budibase, Postiz, Plane, Yoopta integrations complete
- ✅ Agency plan launched with white-label option
- ✅ 300 paying customers
- ✅ <5% monthly churn

**Month 12:**
- ✅ 500 paying customers
- ✅ €100K MRR
- ✅ NPS >50
- ✅ Product-market fit validated
- ✅ Ready for Benelux expansion (Belgium, Luxembourg)

---

## 6. MVP Scope

### Phase 1: Foundation (Months 1-3)

**Core Features:**

✅ **Frappe CRM Enhancement**
- Lead capture forms with KVK auto-lookup
- Visual pipeline with drag-drop
- Contact and company management
- Activity tracking (calls, meetings, emails)
- Custom fields for Dutch business data
- Mobile-responsive interface

✅ **Custom Dutch Accounting Module**
- Quote creation with branded templates
- PDF generation with Dutch formatting (€1.234,56)
- Invoice generation from accepted quotes
- BTW calculation (0%, 9%, 21%)
- Payment tracking
- Basic reporting (revenue, outstanding invoices)

✅ **iDEAL Payment Integration (via Mollie)**
- Payment link generation
- Hosted payment page
- Automatic invoice status updates
- Payment confirmation emails
- Webhook handling for real-time updates

✅ **Cal.com Integration**
- Booking webhook to CRM
- Automatic contact creation
- Discovery call scheduling
- Calendar sync
- Embed booking pages in landing pages

✅ **Email Automation (Basic)**
- Quote follow-up after 3/7 days
- Payment thank you messages
- Invoice overdue reminders (14/21/28 days)
- Dutch email templates

**Out of Scope for Phase 1:**
- Advanced workflow builder
- Marketing automation sequences
- Multi-language support (Dutch only)
- White-label functionality
- Native mobile apps
- Advanced analytics/reporting
- E-commerce functionality

**Success Criteria:**
- 50 paying customers
- Core workflow completable in <10 minutes
- Zero critical bugs in payment flow
- 95% uptime
- 30% trial-to-paid conversion

### Phase 2: Engagement & Marketing (Months 4-6)

**Core Features:**

✅ **Listmonk Email Marketing Integration**
- CRM contact sync to subscriber lists
- Segment by CRM stage/tags
- Newsletter campaigns
- Drip sequence triggers from CRM events
- Email open/click tracking back to CRM

✅ **Postiz Social Media Management**
- Schedule posts across platforms
- Social media calendar
- Engagement tracking
- Content library
- Link to CRM for customer stories

✅ **Frappe Drive Implementation**
- Document storage per contact/deal
- Quote and invoice attachment storage
- Client file sharing
- Version control
- Integration with email

✅ **Frappe Helpdesk Implementation**
- Support ticket creation
- Customer self-service portal
- SLA tracking
- Integration with CRM for 360° customer view
- Email-to-ticket conversion

✅ **Frappe LMS Implementation**
- Customer onboarding courses
- Video tutorials
- Progress tracking
- Certificate generation
- Knowledge base articles

**Success Criteria:**
- 175 paying customers
- 70% customers use 3+ modules
- <7% monthly churn
- Email open rates >25%
- Support ticket resolution <24 hours

### Phase 3: Commerce & Automation (Months 7-9)

**Core Features:**

✅ **Frappe Webshop Integration**
- Product catalog
- Shopping cart
- Order management
- Integration with accounting module for invoices
- Automatic fulfillment workflows

✅ **Frappe Payments Expansion**
- Subscription management
- Recurring billing
- Payment plans
- Bancontact support
- Credit card processing

✅ **Frappe Chat Implementation**
- Live chat widget
- Team collaboration
- Customer messaging
- Integration with Helpdesk
- Mobile app for team

✅ **Budibase Low-Code Platform**
- Custom app builder access for customers
- Pre-built workflow templates
- Database connection via API wrapper
- Customer portal customization
- Internal tool creation

✅ **Plane Project Management Integration**
- Auto-create projects from accepted quotes
- Task management
- Client portal for project visibility
- Milestone tracking
- Integration with invoicing (bill on completion)

**Success Criteria:**
- 300 paying customers
- 15% expansion revenue from upsells
- 80% customers report 10+ hours weekly saved
- Subscription billing automated
- Zero failed recurring payments

### Phase 4: Advanced Features & Scale (Months 10-12)

**Core Features:**

✅ **Yoopta Editor Integration**
- Block-based content editor
- Blog post creation in Frappe Builder
- Rich quote descriptions
- Email template design
- Knowledge base authoring

✅ **Advanced Workflow Builder**
- Visual workflow designer
- Multi-step automation
- Conditional logic
- Trigger library (CRM events, time-based, webhook)
- Custom actions

✅ **Agency White-Label**
- Custom domain per client
- Brand customization (logo, colors)
- Client user management
- Separate billing per client
- Agency dashboard

✅ **Advanced Analytics & Reporting**
- Revenue dashboards
- Sales pipeline analytics
- Customer lifetime value tracking
- Cohort analysis
- Export to Exact Online, Twinfield, Snelstart

✅ **API & Webhook Library**
- Public API documentation
- Webhook event library
- Zapier integration
- Custom integration support
- Developer portal

**Success Criteria:**
- 500 paying customers
- €100K MRR
- NPS >50
- <5% monthly churn
- 30% of revenue from agencies
- Product-market fit validated

### MVP Development Timeline

```
Months 1-3: Foundation Phase
├── Week 1-4: Custom Accounting Module (Quote, Invoice, Payment)
├── Week 5-6: Mollie iDEAL Integration
├── Week 7-8: Cal.com Integration
├── Week 9-10: Email Automation Setup
├── Week 11-12: Testing & Bug Fixes
└── Launch: Beta with 10 pilot customers

Months 4-6: Engagement Phase
├── Week 13-14: Listmonk Integration
├── Week 15-16: Postiz Integration
├── Week 17-18: Frappe Drive Setup
├── Week 19-20: Frappe Helpdesk Setup
├── Week 21-22: Frappe LMS Setup
├── Week 23-24: Testing & Optimization
└── Launch: Open beta to 100 customers

Months 7-9: Commerce Phase
├── Week 25-26: Frappe Webshop Setup
├── Week 27-28: Frappe Payments Expansion
├── Week 29-30: Frappe Chat Setup
├── Week 31-32: Budibase Integration
├── Week 33-34: Plane Integration
├── Week 35-36: Testing & Optimization
└── Launch: Full public release

Months 10-12: Scale Phase
├── Week 37-38: Yoopta Editor Integration
├── Week 39-40: Advanced Workflow Builder
├── Week 41-42: Agency White-Label
├── Week 43-44: Advanced Analytics
├── Week 45-46: API & Webhooks
├── Week 47-48: Testing & Documentation
└── Launch: Enterprise-ready platform
```

---

## 7. Post-MVP Vision

### Geographic Expansion (Months 13-18)

**Belgium Market Entry:**
- Bancontact payment method priority
- French language support
- Belgian bookkeeping integration (Octopus, WinBooks)
- Belgian Chamber of Commerce (KBO) API
- Flemish and Walloon market customization

**Luxembourg Market Entry:**
- Multi-language support (French, German, Luxembourgish)
- Luxembourg VAT compliance
- Integration with Luxembourg bookkeeping standards
- RCSL (Registre de Commerce) integration

**German Market Expansion:**
- German language support
- German invoice requirements (address formats, tax ID)
- Integration with DATEV bookkeeping
- Handelsregister API integration
- GoBD compliance (German accounting standards)

### Advanced AI Features (Months 18-24)

**AI Quote Generation:**
- Analyze past quotes to suggest line items
- Automatic pricing recommendations
- Quote description auto-generation from brief input
- Competitive pricing intelligence

**AI Email Writing:**
- Generate personalized follow-up emails
- Tone adjustment (formal/casual)
- Dutch language optimization
- A/B testing suggestions

**AI Lead Scoring:**
- Predict likelihood to convert based on behavior
- Suggest next best action per lead
- Prioritize high-value opportunities
- Churn risk prediction

**AI Chatbot:**
- Customer support automation
- FAQ handling
- Intelligent routing to human agents
- Multi-language support

### Platform Marketplace (Months 24+)

**App Marketplace:**
- Third-party integrations
- Community-built extensions
- Frappe app ecosystem integration
- Revenue sharing model for developers

**Template Marketplace:**
- Pre-built quote templates by industry
- Email sequence templates
- Workflow automation templates
- Landing page templates

**Service Provider Network:**
- Certified Funnel Synergy consultants
- Implementation partners
- Training and onboarding services
- Custom development marketplace

### Advanced Features

**Multi-Currency Support:**
- EUR, USD, GBP, CHF support
- Automatic exchange rate conversion
- Multi-currency reporting
- Cross-border invoicing compliance

**Advanced Inventory Management:**
- Stock tracking
- Product variants
- Supplier management
- Purchase order automation

**Time Tracking & Project Billing:**
- Time tracking per project
- Billable hours tracking
- Automatic invoice generation from time entries
- Team time management

**Mobile Native Apps:**
- iOS app for on-the-go CRM access
- Android app
- Offline mode
- Push notifications

**Advanced Reporting:**
- Custom report builder
- Predictive analytics
- Benchmarking against industry averages
- Goal tracking and forecasting

---

## 8. Technical Considerations

### Platform Requirements

**Target Platforms:**
- Web application (primary interface)
- Mobile-responsive design for tablets and smartphones
- Browser support: Chrome 90+, Firefox 88+, Safari 14+, Edge 90+
- Progressive Web App (PWA) for mobile home screen installation

**Performance Requirements:**
- Page load time: <2 seconds for core workflows
- Time to Interactive (TTI): <3 seconds
- Core Web Vitals: Pass all metrics (LCP, FID, CLS)
- Database query response: <100ms for 95% of queries
- API response time: <200ms average
- Support 1,000+ concurrent users per organization

### Technology Stack

**Backend:**
- **Framework:** Frappe Framework 15.x (Python-based)
- **Language:** Python 3.10+
- **Database:** MariaDB 10.6+ (required by Frappe)
- **Cache:** Redis 6.x (for sessions, queues, pub/sub)
- **Queue:** Frappe's built-in job queue (RQ)
- **File Storage:** Local filesystem with CDN (future: S3 compatible)

**Frontend:**
- **Framework:** Frappe's built-in frontend stack
- **UI Library:** Frappe UI components
- **Additional:** React 18+ for custom components
- **Styling:** Tailwind CSS 3.x
- **Build Tool:** Vite (via Frappe)

**Infrastructure:**
- **Hosting:** Self-hosted on LiteSpeed server (not NGINX)
- **Process Manager:** Supervisor for Frappe processes
- **Web Server:** LiteSpeed with reverse proxy
- **SSL:** Let's Encrypt via Certbot
- **Backup:** Daily automated backups to remote storage
- **Monitoring:** Frappe built-in monitoring + Sentry for errors

### Repository Structure

```
frappe-bench/
├── apps/
│   ├── frappe/               # Core Frappe framework
│   ├── erpnext/              # ERPNext (limited use)
│   ├── crm/                  # Frappe CRM
│   ├── builder/              # Frappe Builder
│   ├── drive/                # Frappe Drive
│   ├── helpdesk/             # Frappe Helpdesk
│   ├── lms/                  # Frappe LMS
│   ├── payments/             # Frappe Payments
│   ├── webshop/              # Frappe Webshop
│   ├── chat/                 # Frappe Chat
│   └── funnel_synergy/       # CUSTOM APP (main)
│       ├── funnel_synergy/
│       │   ├── accounting/   # Custom Accounting Module
│       │   │   ├── doctype/
│       │   │   │   ├── quote/
│       │   │   │   ├── invoice/
│       │   │   │   ├── payment_entry/
│       │   │   │   ├── btw_report/
│       │   │   │   └── product/
│       │   │   └── utils/
│       │   │       ├── dutch_formatting.py
│       │   │       ├── btw_calculator.py
│       │   │       └── pdf_generator.py
│       │   ├── integrations/
│       │   │   ├── kvk_api.py
│       │   │   ├── mollie.py
│       │   │   ├── calcom.py
│       │   │   ├── listmonk.py
│       │   │   ├── postiz.py
│       │   │   ├── plane.py
│       │   │   ├── budibase.py
│       │   │   └── yoopta.py
│       │   ├── public/
│       │   │   ├── css/
│       │   │   └── js/
│       │   ├── templates/
│       │   │   ├── email/
│       │   │   └── pdf/
│       │   └── hooks.py
│       └── requirements.txt
└── sites/
    └── funnel-synergy.com/
        └── site_config.json
```

### Service Architecture

**Monolithic Architecture (Frappe Default):**
- All modules run within single Frappe bench
- Shared database per site (multi-tenant via doc-level permissions)
- Inter-module communication via Frappe's event system
- Background jobs via Frappe's RQ queue

**External Service Integration:**
- RESTful API calls to external tools (Cal.com, Listmonk, etc.)
- Webhook receivers for real-time updates
- OAuth 2.0 for authenticated integrations
- API rate limiting and retry logic

**Database Design:**
- Multi-tenant via Frappe's built-in row-level security
- One database per bench, partitioned by organization
- Custom fields stored in JSON for flexibility
- Indexed fields for performance (email, KVK, invoice_number)

### Integration Requirements

**KVK (Chamber of Commerce) API:**
- API Endpoint: https://api.kvk.nl/api/v1/basisprofielen
- Authentication: API key
- Rate Limit: 250 requests/hour
- Cache responses for 30 days

**Mollie Payment Gateway:**
- API Version: v2
- Authentication: Bearer token
- Webhooks: Real-time payment status updates
- Supported Methods: iDEAL, Bancontact, Credit Card, Bank Transfer

**Cal.com Webhooks:**
- Events: booking.created, booking.cancelled, booking.rescheduled
- Signature verification: HMAC SHA256
- Retry logic: Exponential backoff

**Listmonk API:**
- Self-hosted instance
- RESTful API for subscriber management
- Campaign trigger API
- Webhook for tracking events

**Budibase Integration:**
- REST API wrapper for MariaDB access
- OAuth for user authentication
- Shared data models via API
- Custom app embedding via iframe

### Security & Compliance

**Authentication:**
- Frappe's built-in auth system
- Two-factor authentication (2FA) support
- Session management with Redis
- Password policy enforcement (min 8 chars, complexity rules)

**Authorization:**
- Role-based access control (RBAC)
- Document-level permissions
- Row-level security per organization
- API key management for integrations

**Data Protection:**
- GDPR compliance (EU data residency)
- Data encryption at rest (MariaDB encryption)
- Data encryption in transit (TLS 1.3)
- Regular automated backups (daily, retained 30 days)
- Right to erasure (delete all user data on request)

**Payment Security:**
- PCI DSS compliance via Mollie (Level 1 certified)
- No credit card storage on our servers
- Tokenized payment methods only
- Webhook signature verification

**Infrastructure Security:**
- Firewall rules (only 80, 443 exposed)
- SSH key-only access
- Fail2ban for brute force protection
- Regular security updates via unattended-upgrades
- Intrusion detection (OSSEC)

### Custom Accounting Module Architecture

**Core Components:**

**1. DocTypes (Data Models):**
```python
# Quote, Invoice, Payment Entry, BTW Report, Product
# (See detailed schema in Section 3)
```

**2. PDF Generation:**
```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/accounting/utils/pdf_generator.py

import frappe
from frappe.utils.pdf import get_pdf
from frappe.utils.jinja import render_template

def generate_invoice_pdf(invoice_name):
    """Generate PDF for invoice with Dutch formatting"""
    invoice = frappe.get_doc("Invoice", invoice_name)

    # Render HTML template
    html = render_template(
        "templates/pdf/invoice.html",
        {
            "invoice": invoice,
            "company": frappe.get_doc("Company", invoice.company),
            "customer": frappe.get_doc("Contact", invoice.customer)
        }
    )

    # Generate PDF
    pdf = get_pdf(html, {
        "margin-top": "15mm",
        "margin-bottom": "15mm",
        "margin-left": "15mm",
        "margin-right": "15mm",
        "page-size": "A4"
    })

    # Attach to invoice
    file_name = f"Factuur-{invoice.invoice_number}.pdf"
    save_file(file_name, pdf, "Invoice", invoice.name, is_private=0)

    return file_name
```

**3. Email Notifications:**
```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/accounting/utils/email.py

def send_invoice_email(invoice_name):
    """Send invoice to customer with payment link"""
    invoice = frappe.get_doc("Invoice", invoice_name)
    contact = frappe.get_doc("Contact", invoice.customer)

    # Generate PDF if not exists
    if not invoice.pdf_file:
        invoice.pdf_file = generate_invoice_pdf(invoice_name)
        invoice.save()

    # Render email template
    message = frappe.render_template(
        "templates/email/invoice_notification.html",
        {
            "invoice": invoice,
            "contact": contact,
            "payment_link": invoice.ideal_payment_link
        }
    )

    # Send email
    frappe.sendmail(
        recipients=[contact.email_id],
        subject=f"Factuur {invoice.invoice_number} van {frappe.defaults.get_user_default('company')}",
        message=message,
        attachments=[{
            "fname": invoice.pdf_file,
            "fcontent": frappe.get_doc("File", {"file_url": invoice.pdf_file}).get_content()
        }]
    )

    invoice.email_sent = frappe.utils.now()
    invoice.save()
```

**Development Estimate:**
- Quote Module: 3 weeks
- Invoice Module: 3 weeks
- Payment Integration: 2 weeks
- BTW Reporting: 2 weeks
- PDF Generation: 1 week
- Testing & Bug Fixes: 1 week
- **Total: ~12 weeks (3 months)**

---

## 9. Constraints & Assumptions

### Constraints

**Budget:**
- Bootstrap project - no external funding
- Initial investment: €5,000-10,000 for infrastructure and tools
- Monthly operational costs: €500-1,000 (hosting, services, subscriptions)
- Revenue must cover costs by month 6

**Timeline:**
- 12-month timeline to reach €100K MRR
- Solo developer for first 6 months
- Hire 1-2 contractors after product-market fit (month 6+)
- Must launch MVP within 3 months to validate market

**Resources:**
- Solo founder/developer (full-time)
- No dedicated designer (use Tailwind + Frappe UI)
- No dedicated marketer (founder does marketing)
- Limited customer support capacity (founder-led initially)

**Technical:**
- Must use Frappe Framework (already committed)
- MariaDB database only (Frappe requirement)
- Self-hosted on existing LiteSpeed server
- Limited budget for external APIs (KVK, Mollie, etc.)
- Cannot afford enterprise-level monitoring/observability tools initially

**Regulatory:**
- GDPR compliance mandatory (EU market)
- Must support Dutch bookkeeping standards
- BTW reporting requirements
- PCI DSS compliance via Mollie (no card storage)

### Key Assumptions

**Market Assumptions:**
- Dutch SMBs are actively seeking GoHighLevel alternative
- Target market is willing to pay €79-499/month for integrated solution
- "Dutch-first" positioning is strong differentiator
- Word-of-mouth and referrals will drive 20%+ growth
- No major competitor will launch similar offering in next 12 months

**Product Assumptions:**
- Frappe Framework is stable and scalable for our needs
- Custom accounting module can be built in 3 months
- External tool integrations (Cal.com, Listmonk, etc.) are reliable
- Users prefer integrated solution over best-of-breed tools
- 30% trial-to-paid conversion is achievable with good onboarding

**Technical Assumptions:**
- Frappe's multi-tenancy is sufficient (no custom isolation needed)
- MariaDB can scale to 500+ organizations on single server
- LiteSpeed server can handle 1,000+ concurrent users
- External APIs (KVK, Mollie) are reliable and stable
- Webhook-based integrations are sufficient (no need for complex queues)

**Business Assumptions:**
- 50% of revenue comes from SMBs, 24% from ZZP'ers, 26% from agencies
- Average customer lifetime: 20 months (LTV €3,180 for SMB)
- Customer acquisition cost via content marketing: <€150
- Support burden: <10 hours/week per 100 customers
- Churn rate: 5% monthly after initial 90 days

**Go-to-Market Assumptions:**
- Content marketing (blog, YouTube) drives 60% of leads
- LinkedIn outreach drives 20% of leads
- Referrals drive 20% of leads
- No paid advertising budget for first 6 months
- Founder's network provides 20-30 beta customers

**User Behavior Assumptions:**
- Users will adopt new tool within 30 days
- Core workflow (lead→quote→payment) is used daily
- Users will explore additional modules after core adoption
- 70% of users will use 3+ modules regularly
- Users prefer self-service onboarding over live demos

---

## 10. Risks & Open Questions

### Key Risks

**Risk 1: Development Timeline Overruns**
- **Description:** Custom accounting module takes longer than 3 months to build
- **Impact:** High - Delays MVP launch, reduces time for market validation
- **Likelihood:** Medium - Custom module is complex, no existing templates
- **Mitigation:**
  - Start with absolute MVP features (quote, invoice, payment only)
  - Defer BTW reporting and bookkeeping export to Phase 2
  - Consider hiring Frappe contractor for 4-week sprint
  - Use existing Frappe Invoice doctype as starting point and customize
- **Contingency:** If delayed beyond month 4, launch without custom module using ERPNext invoicing temporarily

**Risk 2: Integration Complexity**
- **Description:** External tool integrations (Cal.com, Listmonk, Budibase) are more complex than expected
- **Impact:** Medium - Reduces feature completeness, delays Phase 2/3 launches
- **Likelihood:** Medium - APIs may have limitations, webhooks may be unreliable
- **Mitigation:**
  - Build integrations sequentially, not in parallel
  - Start with simplest integration (Cal.com) to learn patterns
  - Document API limitations early
  - Build robust error handling and retry logic
  - Have fallback manual workflows for each integration
- **Contingency:** Launch without problematic integrations, focus on core accounting workflow

**Risk 3: Frappe Framework Limitations**
- **Description:** Frappe's architecture or performance doesn't meet requirements
- **Impact:** Critical - May require platform migration
- **Likelihood:** Low - Frappe is proven for ERPNext (large user base)
- **Mitigation:**
  - Test multi-tenancy and performance early (month 1)
  - Benchmark with 100+ test organizations
  - Engage Frappe community for best practices
  - Consider Frappe cloud hosting if self-hosted struggles
- **Contingency:** Migrate to Next.js/Supabase stack (original architecture) - 6+ month delay

**Risk 4: Market Adoption Slower Than Expected**
- **Description:** Trial signups or conversion rates below projections
- **Impact:** High - Revenue targets missed, runway shortened
- **Likelihood:** Medium - New brand, competitive market
- **Mitigation:**
  - Launch aggressive content marketing campaign (month 1)
  - Offer extended 30-day trial initially
  - Build in public on LinkedIn/Twitter for community
  - Offer free migration assistance from existing tools
  - Create comparison pages vs GoHighLevel, MoneyBird, etc.
- **Contingency:** Adjust pricing (lower initial tier), extend runway via consulting work

**Risk 5: Solo Founder Burnout**
- **Description:** Building, marketing, and supporting solo leads to burnout
- **Impact:** Critical - Development stalls, quality suffers
- **Likelihood:** Medium-High - Typical solo founder challenge
- **Mitigation:**
  - Set strict work-life boundaries (no evenings/weekends after month 3)
  - Hire VA for customer support after 50 customers
  - Automate repetitive tasks aggressively
  - Build community for peer support
  - Plan 1-week break every quarter
- **Contingency:** Bring on co-founder or pause development temporarily

**Risk 6: Payment Processing Issues**
- **Description:** Mollie integration bugs lead to failed payments or incorrect invoicing
- **Impact:** Critical - Revenue loss, customer trust damaged
- **Likelihood:** Low-Medium - Payment integrations are notoriously tricky
- **Mitigation:**
  - Extensive testing with Mollie test mode
  - Manual review of first 100 payments
  - Real-time monitoring and alerts for payment failures
  - Clear error messages and support for payment issues
  - Backup manual payment entry process
- **Contingency:** Temporary manual payment handling while bugs are fixed

**Risk 7: GDPR Compliance Issues**
- **Description:** Data handling or privacy practices violate GDPR
- **Impact:** Critical - Fines, legal issues, reputation damage
- **Likelihood:** Low - But consequences severe
- **Mitigation:**
  - GDPR audit before launch (hire consultant for €1-2K)
  - Clear privacy policy and terms of service
  - Data processing agreements for all integrations
  - Right to erasure functionality built into platform
  - Regular compliance reviews
- **Contingency:** Immediate remediation, legal counsel, transparent communication

### Open Questions

**Product Questions:**

1. **Should we support multi-currency from day one?**
   - **Context:** Benelux expansion requires EUR (NL, BE, LU), but some customers may invoice internationally
   - **Decision Needed By:** Month 2
   - **Research Needed:** Survey beta customers on international invoicing needs

2. **What level of customization should quotes/invoices support?**
   - **Context:** Balance between flexibility and simplicity
   - **Decision Needed By:** Month 1 (before custom module development)
   - **Research Needed:** Analyze MoneyBird and Exact Online templates

3. **Should we build native mobile apps or focus on PWA?**
   - **Context:** Mobile access needed, but native apps expensive
   - **Decision Needed By:** Month 6
   - **Research Needed:** Analyze mobile usage patterns in first 100 customers

4. **How many quote/invoice templates should we provide?**
   - **Context:** Need variety but maintenance burden increases
   - **Decision Needed By:** Month 2
   - **Research Needed:** Identify 5 most common Dutch business types

5. **Should Budibase be deeply integrated or just linked?**
   - **Context:** Deep integration complex (MariaDB vs PostgreSQL), but more valuable
   - **Decision Needed By:** Month 7
   - **Research Needed:** Test API wrapper performance and reliability

**Technical Questions:**

1. **Can MariaDB handle 500+ organizations on single server?**
   - **Context:** Multi-tenancy performance critical
   - **Decision Needed By:** Month 1
   - **Research Needed:** Load testing with realistic data volumes

2. **Should we use Frappe's built-in email or external service (Postmark)?**
   - **Context:** Deliverability vs cost vs complexity
   - **Decision Needed By:** Month 2
   - **Research Needed:** Test Frappe email deliverability, compare costs

3. **How to handle Budibase's PostgreSQL preference with Frappe's MariaDB?**
   - **Context:** Architectural mismatch
   - **Decision Needed By:** Month 6
   - **Research Needed:** Test REST API wrapper, evaluate dual-database setup

4. **Should we build own PDF generation or use Frappe's default?**
   - **Context:** Custom Dutch formatting may need custom renderer
   - **Decision Needed By:** Month 1
   - **Research Needed:** Test Frappe PDF generation with Dutch templates

5. **What backup and disaster recovery strategy?**
   - **Context:** Self-hosted requires manual backups
   - **Decision Needed By:** Month 1 (before launch)
   - **Research Needed:** Evaluate backup tools (Borg, Restic), test restore process

**Business Questions:**

1. **What is optimal pricing for each tier?**
   - **Context:** €79/79/€199/€499 is initial guess
   - **Decision Needed By:** Month 3 (after beta feedback)
   - **Research Needed:** Competitor pricing analysis, willingness-to-pay surveys

2. **Should we offer annual discounts?**
   - **Context:** Improves cash flow but reduces monthly flexibility
   - **Decision Needed By:** Month 4
   - **Research Needed:** Analyze churn patterns, survey customer payment preferences

3. **When should we expand to Belgium?**
   - **Context:** Belgian market is 50% size of Dutch, but dilutes focus
   - **Decision Needed By:** Month 9
   - **Research Needed:** Validate product-market fit in Netherlands first

4. **Should we allow free tier or trial-only?**
   - **Context:** Free tier drives adoption but attracts non-buyers
   - **Decision Needed By:** Month 2
   - **Research Needed:** Analyze competitor free tiers, calculate support cost

5. **What customer success model to use?**
   - **Context:** High-touch vs self-service vs hybrid
   - **Decision Needed By:** Month 4
   - **Research Needed:** Monitor onboarding success rates, support volume

**Market Questions:**

1. **Is "Dutch GoHighLevel alternative" strong enough positioning?**
   - **Context:** May be too narrow or too derivative
   - **Decision Needed By:** Month 1 (before marketing launch)
   - **Research Needed:** Message testing with target audience

2. **What content topics resonate most with target market?**
   - **Context:** Blog/YouTube strategy depends on audience interests
   - **Decision Needed By:** Month 1
   - **Research Needed:** Keyword research, competitor content analysis

3. **Should we target ZZP'ers or SMBs first?**
   - **Context:** Different needs, buying behavior, price sensitivity
   - **Decision Needed By:** Month 2
   - **Research Needed:** Beta customer feedback on most valuable features

4. **What partnerships would accelerate growth?**
   - **Context:** Accountants, bookkeepers, business coaches as referral sources
   - **Decision Needed By:** Month 4
   - **Research Needed:** Identify potential partners, design referral program

5. **How to handle customer education on Frappe ecosystem?**
   - **Context:** Users may not understand "Frappe" but need to know capabilities
   - **Decision Needed By:** Month 3
   - **Research Needed:** Test messaging clarity with beta customers

### Areas Needing Further Research

**Market Research:**
- Detailed competitor pricing and feature analysis (GoHighLevel, Teamleader, Exact Online, MoneyBird)
- Dutch SMB tool usage survey (which tools used, pain points, budget)
- Willingness-to-pay research for integrated platform
- Agency needs assessment (white-label importance, client management workflows)

**Technical Research:**
- Frappe Framework performance benchmarks with 500+ organizations
- MariaDB query optimization for multi-tenant workloads
- PDF generation performance with complex templates
- Webhook reliability and retry strategies for external integrations
- API rate limits for KVK, Mollie, Cal.com, Listmonk

**Product Research:**
- Quote/invoice template preferences by industry
- Most valuable features for ZZP'ers vs SMBs vs agencies
- Onboarding friction points in similar tools
- Mobile usage patterns for CRM and invoicing
- Integration preferences (which tools do users already use?)

**Compliance Research:**
- Complete GDPR compliance checklist for SaaS
- Dutch bookkeeping software export formats (Exact, Twinfield, Snelstart)
- BTW declaration requirements and reporting deadlines
- Invoicing legal requirements (mandatory fields, numbering, retention)

---

## Appendices

### A. Research Summary

**Competitive Analysis:**
- **GoHighLevel:** Strong marketing automation, weak Dutch support, €297/mo starting
- **Teamleader:** Strong CRM, weak marketing, €50/user/mo, Dutch but limited integrations
- **MoneyBird:** Strong invoicing, no CRM, €8-19/mo, Dutch but single-purpose
- **Exact Online:** Comprehensive but complex, €30+/mo, Dutch, enterprise-focused
- **Afas:** Strong ERP/HRM, weak marketing, enterprise pricing, Dutch but overkill for SMBs

**Market Gap Identified:** No integrated CRM + Marketing + Accounting solution optimized for Dutch SMBs at €79-199/mo price point

**User Interview Insights (from initial conversations):**
- "I waste 2 hours daily copying data between MoneyBird and my Excel CRM"
- "GoHighLevel is too complicated - I just want to send quotes and get paid"
- "I lose track of leads because I don't have a system"
- "Waiting 60+ days for payment is killing my cash flow"
- "I'd pay €200/month to get rid of 5 different tools"

### B. Stakeholder Input

**Beta Customer Feedback:**
- [To be gathered during beta phase in months 2-3]

**Advisor Input:**
- [If applicable - accountants, business coaches consulted]

### C. References

- Frappe Framework Documentation: https://frappeframework.com/docs
- Frappe CRM: https://github.com/frappe/crm
- ERPNext: https://erpnext.com/
- Frappe Builder: https://frappe.io/builder
- Cal.com: https://cal.com/
- Listmonk: https://listmonk.app/
- Postiz: https://postiz.com/
- Plane: https://plane.so/
- Budibase: https://budibase.com/
- Yoopta Editor: https://yoopta.dev/
- KVK API: https://developers.kvk.nl/
- Mollie: https://www.mollie.com/
- GoHighLevel: https://www.gohighlevel.com/
- Zenyu PRD: `/Users/timreininga/Documents/Zenyu/Docs/PRD.md`

---

## Next Steps

### Immediate Actions

1. **Week 1: Technical Setup**
   - Set up development environment for custom Funnel Synergy app
   - Create custom Frappe app: `bench new-app funnel_synergy`
   - Initialize git repository
   - Set up project structure (accounting, integrations, templates folders)

2. **Week 1: Design Dutch Invoice Templates**
   - Create 3 professional invoice templates (Modern, Classic, Minimal)
   - Ensure proper Dutch formatting (€1.234,56, DD-MM-YYYY)
   - Include mandatory fields (KVK, BTW, IBAN)
   - Design for PDF generation

3. **Week 2-4: Build Custom Accounting Module**
   - Create Quote DocType with Dutch formatting
   - Create Invoice DocType with payment tracking
   - Create Payment Entry DocType
   - Implement BTW calculation logic
   - Build PDF generation for quotes and invoices

4. **Week 5-6: Mollie Integration**
   - Set up Mollie test account
   - Implement payment link generation
   - Build webhook handler for payment status updates
   - Test iDEAL payment flow end-to-end

5. **Week 7-8: Cal.com Integration**
   - Set up Cal.com test instance
   - Implement webhook handler for bookings
   - Build contact auto-creation from bookings
   - Test calendar sync

6. **Week 9-10: Email Automation**
   - Set up Frappe email queue
   - Create Dutch email templates (quote follow-up, payment thank you, overdue reminders)
   - Implement automated sending based on triggers
   - Test deliverability

7. **Week 11-12: Testing & Launch Prep**
   - End-to-end testing of core workflow
   - Load testing with 10 test organizations
   - Beta customer onboarding preparation
   - Documentation and help articles

8. **Month 4: Marketing Launch**
   - Publish 10 blog posts on Dutch business management topics
   - Create "Funnel Synergy vs GoHighLevel" comparison page
   - Launch LinkedIn campaign targeting Dutch SMBs
   - Start YouTube channel with tutorials

---

## Project Brief Approval

**Prepared By:** [Founder Name]
**Date:** October 1, 2025
**Status:** Ready for Development

This Project Brief has been reviewed and represents the complete vision, requirements, and constraints for Funnel Synergy. Development may now proceed according to the 12-month roadmap outlined in Section 6.

**Next Document:** Technical Architecture Document (to be created in Month 1)