# Epic 10: Frappe Payments Expansion

## Resources

- **GitHub**: https://github.com/frappe/payments
- **Documentation**: https://docs.frappe.io/payments
- **Type**: Frappe Ecosystem App

## Epic Goal

Expand payment capabilities beyond basic Mollie integration by implementing Frappe Payments for subscription management, recurring billing, payment plans, and advanced payment processing features.

## Story 10.1: Frappe Payments Installation & Setup

**As a** developer,
**I want** to install and configure Frappe Payments,
**so that** users can manage complex payment scenarios.

### Acceptance Criteria

- Frappe Payments installed via: `bench get-app payments && bench --site [site] install-app payments`
- Mollie payment gateway configured in Frappe Payments
- Test mode enabled for development
- Payment webhooks configured
- Currency set to EUR
- Payment methods enabled: iDEAL, Bancontact, Credit Card, Bank Transfer
- Payment settings accessible to Organization Admin

### Integration Points

- Integrates with custom accounting module
- Links to CRM for customer payment history
- Links to LMS for course payments
- Links to Webshop for e-commerce transactions

## Story 10.2: Subscription Management

**As a** business owner,
**I want** to offer subscription-based services,
**so that** I have predictable recurring revenue.

### Acceptance Criteria

- Create subscription plans (monthly, quarterly, annual)
- Custom subscription pricing per customer
- Trial periods (7, 14, 30 days)
- Auto-renewal with notifications
- Subscription pause/resume
- Upgrade/downgrade between plans
- Prorated billing on plan changes
- Subscription cancellation workflow
- Failed payment retry logic (3 attempts)
- Dunning emails for failed payments

### Integration Points

- CRM tracks subscription status per contact
- Accounting module generates recurring invoices
- Email automation sends renewal reminders

## Story 10.3: Payment Plans & Installments

**As a** business owner,
**I want** to offer payment plans,
**so that** customers can pay for large purchases over time.

### Acceptance Criteria

- Create payment plans for quotes/invoices
- Custom installment schedules
- Down payment requirements
- Automatic installment reminders
- Track paid vs outstanding installments
- Late payment fees (configurable)
- Early payment discounts
- Payment plan modification (with approval)
- Default handling and collection workflow

### Integration Points

- Link payment plans to quotes/invoices
- Update invoice status as installments paid
- CRM shows payment plan status

## Story 10.4: Multi-Payment Method Support

**As a** customer,
**I want** to choose from multiple payment methods,
**so that** I can pay the way I prefer.

### Acceptance Criteria

- iDEAL (all Dutch banks)
- Bancontact (Belgian customers)
- Credit cards (Visa, Mastercard, Amex)
- SEPA Direct Debit (recurring payments)
- Bank transfer (manual reconciliation)
- PayPal (optional)
- Apple Pay / Google Pay (mobile)
- Payment method restrictions by country
- Save payment methods for future use (tokenization)

### Integration Points

- Mollie handles payment processing
- Saved payment methods stored securely
- Payment method preferences in CRM contact

## Story 10.5: Payment Analytics & Reconciliation

**As a** business owner,
**I want** payment analytics and automatic reconciliation,
**so that** I understand payment performance and reduce manual work.

### Acceptance Criteria

- Payment dashboard with metrics:
  - Total payments this month
  - Payment success rate
  - Failed payment breakdown
  - Payment method distribution
  - Average payment time
- Automatic bank reconciliation
- Payment matching to invoices
- Refund processing
- Dispute management
- Transaction export (CSV, Excel)
- Tax reporting (BTW per payment method)

### Integration Points

- Sync with accounting module for reconciliation
- Dashboard shows payment KPIs
- Export to Dutch bookkeeping software

## Technical Requirements

### Installation

```bash
# Install Frappe Payments
bench get-app payments https://github.com/frappe/payments
bench --site funnel-synergy.com install-app payments

# Configure payment gateway
# Edit site_config.json:
{
  "payment_gateway": "mollie",
  "mollie_api_key": "live_xxxxx",
  "mollie_test_mode": 0,
  "payment_currency": "EUR",
  "payment_success_url": "/payment-success",
  "payment_failure_url": "/payment-failed"
}
```

### API Integration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/integrations/payments.py

import frappe
from frappe import _

@frappe.whitelist()
def create_subscription(contact_name, plan_name, start_date=None):
    """Create subscription for customer"""
    contact = frappe.get_doc("Contact", contact_name)
    plan = frappe.get_doc("Subscription Plan", plan_name)

    subscription = frappe.get_doc({
        "doctype": "Subscription",
        "subscriber": contact.name,
        "subscriber_name": contact.full_name,
        "subscriber_email": contact.email_id,
        "plan": plan_name,
        "start_date": start_date or frappe.utils.today(),
        "billing_interval": plan.billing_interval,
        "billing_interval_count": plan.billing_interval_count,
        "payment_method": "iDEAL"  # or customer preference
    })
    subscription.insert()

    # Create first invoice
    generate_subscription_invoice(subscription.name)

    return subscription.name

@frappe.whitelist()
def create_payment_plan(invoice_name, num_installments, down_payment_percent=0):
    """Create payment plan for invoice"""
    invoice = frappe.get_doc("Invoice", invoice_name)
    total_amount = invoice.total_incl_btw

    down_payment = total_amount * (down_payment_percent / 100)
    installment_amount = (total_amount - down_payment) / num_installments

    payment_plan = frappe.get_doc({
        "doctype": "Payment Plan",
        "invoice": invoice_name,
        "customer": invoice.customer,
        "total_amount": total_amount,
        "down_payment": down_payment,
        "num_installments": num_installments,
        "installment_amount": installment_amount,
        "start_date": frappe.utils.add_days(frappe.utils.today(), 30)
    })
    payment_plan.insert()

    # Create installment schedule
    create_installment_schedule(payment_plan.name)

    return payment_plan.name

def process_webhook(payment_id):
    """Process Mollie webhook"""
    import mollie

    mollie_client = mollie.Client()
    mollie_client.set_api_key(frappe.conf.mollie_api_key)

    payment = mollie_client.payments.get(payment_id)

    if payment.is_paid():
        # Find linked payment request
        payment_request = frappe.db.get_value("Payment Request", {
            "payment_gateway_reference": payment_id
        })

        if payment_request:
            # Update payment request
            pr = frappe.get_doc("Payment Request", payment_request)
            pr.status = "Paid"
            pr.save()

            # Create payment entry
            create_payment_entry_from_request(pr)

    elif payment.is_failed():
        # Handle failed payment
        handle_failed_payment(payment_id)
```

## Development Estimate

- Installation & Setup: 1 day
- Subscription management: 4 days
- Payment plans: 3 days
- Multi-payment methods: 2 days
- Analytics & reconciliation: 3 days
- Testing: 2 days
- **Total: ~15 days (3 weeks)**

## Success Metrics

- 40% of customers on subscription plans by month 12
- Payment success rate >95%
- Failed payment recovery rate >60%
- Average payment processing time <2 minutes
- Automatic reconciliation accuracy >98%
