# Epic 8: Frappe Helpdesk Integration (Support & Tickets)

## Resources

- **GitHub**: https://github.com/frappe/helpdesk
- **Documentation**: https://docs.frappe.io/helpdesk
- **Type**: Frappe Ecosystem App

## Epic Goal

Integrate Frappe Helpdesk to provide professional customer support with ticket management, SLA tracking, and a customer self-service portal. This creates a complete 360° customer view by linking support tickets to CRM contacts and deals.

## Story 8.1: Frappe Helpdesk Installation & Configuration

**As a** developer,
**I want** to install and configure Frappe Helpdesk,
**so that** users can manage customer support tickets efficiently.

### Acceptance Criteria

- Frappe Helpdesk installed via: `bench get-app helpdesk && bench --site [site] install-app helpdesk`
- Helpdesk accessible from main navigation
- Support email configured (support@funnel-synergy.com)
- Email-to-ticket conversion enabled
- Default ticket categories created (Technical, Billing, General, Feature Request)
- Dutch email templates for ticket responses
- Helpdesk settings accessible to Organization Admin
- Custom fields for linking to CRM contacts

### Integration Points

- Links to CRM for customer context
- Links to accounting for billing-related tickets
- Links to Drive for attachment storage

## Story 8.2: Ticket Management System

**As a** support agent,
**I want** a comprehensive ticket management interface,
**so that** I can resolve customer issues efficiently.

### Acceptance Criteria

- Create tickets manually or via email
- Assign tickets to team members
- Ticket priorities: Low, Normal, High, Urgent
- Ticket statuses: Open, In Progress, Waiting on Customer, Resolved, Closed
- Ticket categories with custom tags
- Internal notes (not visible to customer)
- Public responses (sent to customer via email)
- File attachments (images, logs, screenshots)
- Ticket merge functionality for duplicates
- Bulk actions (assign, close, tag)

### Integration Points

- Auto-link tickets to CRM contact by email
- Show open tickets on CRM contact page
- Create CRM activity when ticket created/resolved

## Story 8.3: Customer Self-Service Portal

**As a** customer,
**I want** to access a self-service portal,
**so that** I can find answers and track my support requests.

### Acceptance Criteria

- Public-facing customer portal (portal.funnel-synergy.com)
- Knowledge base with searchable articles
- FAQ section with common questions
- Submit new ticket from portal
- View ticket history and status
- Add comments to existing tickets
- Attachment uploads from portal
- Email notifications for ticket updates
- Mobile-responsive design
- Dutch language interface

### Integration Points

- Portal login uses same credentials as main app
- Portal shows customer's CRM contact information
- Portal displays related invoices and quotes

## Story 8.4: SLA Tracking & Automation

**As a** business owner,
**I want** SLA tracking and automatic escalation,
**so that** no customer issue is neglected.

### Acceptance Criteria

- Define SLA rules by priority:
  - Urgent: First response 1 hour, resolution 4 hours
  - High: First response 4 hours, resolution 24 hours
  - Normal: First response 24 hours, resolution 72 hours
  - Low: First response 48 hours, resolution 1 week
- Visual SLA countdown timer on tickets
- Automatic escalation when SLA at risk
- Email notifications for SLA breaches
- SLA reports and analytics
- Pause SLA when waiting on customer
- Override SLA for specific customers (premium support)

### Integration Points

- CRM customer tier affects SLA (premium customers get faster response)
- Slack/email alerts for SLA breaches
- Dashboard widget showing SLA compliance

## Story 8.5: Support Analytics & Reporting

**As a** business owner,
**I want** insights into support performance,
**so that** I can improve customer satisfaction.

### Acceptance Criteria

- Support metrics dashboard:
  - Open vs closed tickets
  - Average resolution time
  - First response time
  - SLA compliance rate
  - Customer satisfaction score (CSAT)
- Agent performance metrics:
  - Tickets resolved per agent
  - Average response time
  - Customer ratings
- Ticket trends over time
- Most common ticket categories
- Peak support hours analysis
- Export reports to PDF/CSV

### Integration Points

- Link support metrics to CRM customer satisfaction
- Include support stats in main dashboard
- Revenue per support ticket (link to invoices)

## Technical Requirements

### Installation

```bash
# Install Frappe Helpdesk
bench get-app helpdesk https://github.com/frappe/helpdesk
bench --site funnel-synergy.com install-app helpdesk

# Configure email settings
# Edit site_config.json:
{
  "helpdesk_support_email": "support@funnel-synergy.com",
  "helpdesk_email_to_ticket": 1,
  "helpdesk_portal_enabled": 1,
  "helpdesk_portal_url": "https://portal.funnel-synergy.com"
}
```

### API Integration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/integrations/helpdesk.py

import frappe
from frappe import _

@frappe.whitelist()
def create_ticket_from_crm(contact_name, subject, description, priority="Medium"):
    """Create helpdesk ticket from CRM contact"""
    contact = frappe.get_doc("Contact", contact_name)

    ticket = frappe.get_doc({
        "doctype": "HD Ticket",
        "subject": subject,
        "description": description,
        "contact": contact_name,
        "customer_name": contact.full_name,
        "customer_email": contact.email_id,
        "priority": priority,
        "status": "Open",
        "raised_by": frappe.session.user
    })
    ticket.insert()

    # Create CRM activity
    frappe.get_doc({
        "doctype": "CRM Activity",
        "contact": contact_name,
        "activity_type": "Support Ticket",
        "title": f"Support Ticket: {subject}",
        "description": description,
        "helpdesk_ticket": ticket.name,
        "status": "Open"
    }).insert()

    # Send notification
    send_ticket_created_email(ticket.name)

    return ticket.name

@frappe.whitelist()
def link_ticket_to_deal(ticket_name, deal_name):
    """Link support ticket to CRM deal"""
    ticket = frappe.get_doc("HD Ticket", ticket_name)
    ticket.crm_deal = deal_name
    ticket.save()

    # Add note to deal
    frappe.get_doc({
        "doctype": "CRM Note",
        "deal": deal_name,
        "note": f"Support ticket created: {ticket.subject}",
        "note_type": "Support"
    }).insert()

@frappe.whitelist()
def get_customer_tickets(contact_name):
    """Get all tickets for a customer"""
    tickets = frappe.get_all("HD Ticket",
        filters={"contact": contact_name},
        fields=["name", "subject", "status", "priority", "creation", "modified"],
        order_by="modified desc"
    )
    return tickets

def sync_ticket_to_crm_activity(doc, method):
    """Sync ticket status changes to CRM activity"""
    if doc.contact:
        # Find linked CRM activity
        activity = frappe.db.get_value("CRM Activity", {
            "helpdesk_ticket": doc.name
        })

        if activity:
            activity_doc = frappe.get_doc("CRM Activity", activity)
            activity_doc.status = doc.status
            activity_doc.save()
```

### Hooks Configuration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/hooks.py

# Document events for Helpdesk integration
doc_events = {
    "HD Ticket": {
        "on_update": "funnel_synergy.integrations.helpdesk.sync_ticket_to_crm_activity",
        "after_insert": "funnel_synergy.integrations.helpdesk.notify_crm_on_ticket_create"
    }
}

# Scheduled tasks for SLA monitoring
scheduler_events = {
    "cron": {
        "*/15 * * * *": [  # Every 15 minutes
            "funnel_synergy.integrations.helpdesk.check_sla_breaches"
        ]
    }
}
```

### SLA Automation

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/integrations/helpdesk.py

def check_sla_breaches():
    """Check for SLA breaches and send notifications"""
    from frappe.utils import now_datetime, time_diff_in_hours

    open_tickets = frappe.get_all("HD Ticket",
        filters={"status": ["in", ["Open", "In Progress"]]},
        fields=["name", "priority", "creation", "first_responded_on"]
    )

    for ticket in open_tickets:
        hours_open = time_diff_in_hours(now_datetime(), ticket.creation)
        sla_limit = get_sla_limit(ticket.priority)

        if not ticket.first_responded_on and hours_open > sla_limit["first_response"]:
            # SLA breach - escalate
            escalate_ticket(ticket.name, "First Response SLA Breach")

        if hours_open > sla_limit["resolution"]:
            # Resolution SLA at risk
            send_sla_warning(ticket.name)

def get_sla_limit(priority):
    """Get SLA limits based on priority"""
    sla_matrix = {
        "Urgent": {"first_response": 1, "resolution": 4},
        "High": {"first_response": 4, "resolution": 24},
        "Normal": {"first_response": 24, "resolution": 72},
        "Low": {"first_response": 48, "resolution": 168}
    }
    return sla_matrix.get(priority, sla_matrix["Normal"])
```

## Development Estimate

- Installation & Setup: 1 day
- Ticket management interface: 3 days
- Customer portal: 3 days
- SLA tracking & automation: 2 days
- Analytics & reporting: 2 days
- CRM integration: 2 days
- Testing & Bug Fixes: 2 days
- **Total: ~15 days (3 weeks)**

## Success Metrics

- Average first response time <2 hours
- 95%+ SLA compliance rate
- Customer satisfaction (CSAT) score >4.5/5
- 60% of customers use self-service portal
- Ticket resolution time <24 hours for 80% of tickets
