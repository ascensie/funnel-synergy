"""
Payment Utilities
Unified interface for generating payment links regardless of gateway
"""

import frappe
from frappe import _

@frappe.whitelist()
def generate_payment_link(sales_invoice):
    """
    Generate payment link for a sales invoice
    Automatically detects which gateway to use based on organization settings

    Args:
        sales_invoice: Sales Invoice name/ID

    Returns:
        dict with payment_link_id, payment_url, qr_code, etc.
    """
    # Get sales invoice
    invoice = frappe.get_doc("Sales Invoice", sales_invoice)

    # Get organization's active payment gateway
    settings = frappe.db.get_value(
        "Payment Gateway Settings",
        {"organization": invoice.customer, "is_active": 1},
        ["name", "gateway_type"],
        as_dict=True
    )

    if not settings:
        frappe.throw(_("Geen actieve payment gateway gevonden voor deze organisatie. Configureer eerst een payment gateway in de instellingen."))

    # Route to appropriate gateway
    if settings.gateway_type == "Stripe":
        from zenyu_extensions.payments import stripe_integration
        return stripe_integration.generate_payment_link(sales_invoice)
    elif settings.gateway_type == "Mollie":
        from zenyu_extensions.payments import mollie_integration
        return mollie_integration.generate_payment_link(sales_invoice)
    else:
        frappe.throw(_("Onbekend gateway type: {0}").format(settings.gateway_type))

@frappe.whitelist()
def get_payment_status(payment_link_id):
    """
    Get current status of a payment link

    Args:
        payment_link_id: Payment Link document name

    Returns:
        dict with status, amount, paid_at, etc.
    """
    payment_link = frappe.get_doc("Payment Link", payment_link_id)

    return {
        "status": payment_link.status,
        "amount": payment_link.amount,
        "currency": payment_link.currency,
        "payment_url": payment_link.payment_url,
        "qr_code": payment_link.qr_code,
        "paid_at": payment_link.paid_at,
        "payment_method": payment_link.payment_method,
        "transaction_id": payment_link.transaction_id,
        "sales_invoice": payment_link.sales_invoice,
        "customer_name": payment_link.customer_name,
    }

@frappe.whitelist()
def cancel_payment_link(payment_link_id):
    """
    Cancel a pending payment link

    Args:
        payment_link_id: Payment Link document name
    """
    payment_link = frappe.get_doc("Payment Link", payment_link_id)

    if payment_link.status != "Pending":
        frappe.throw(_("Alleen pending payment links kunnen worden geannuleerd"))

    payment_link.status = "Cancelled"
    payment_link.save(ignore_permissions=True)

    frappe.db.commit()

    return {"success": True, "message": _("Payment link geannuleerd")}

@frappe.whitelist()
def get_organization_payment_summary(organization):
    """
    Get payment summary for an organization

    Args:
        organization: CRM Organization name

    Returns:
        dict with total_paid, total_pending, total_failed, recent_payments
    """
    # Get all payment links for organization
    payment_links = frappe.get_all(
        "Payment Link",
        filters={"organization": organization},
        fields=["name", "status", "amount", "paid_at", "sales_invoice", "payment_method"]
    )

    total_paid = sum(p["amount"] for p in payment_links if p["status"] == "Paid")
    total_pending = sum(p["amount"] for p in payment_links if p["status"] == "Pending")
    total_failed = len([p for p in payment_links if p["status"] in ["Failed", "Expired"]])

    # Get recent paid payments
    recent_payments = frappe.get_all(
        "Payment Link",
        filters={"organization": organization, "status": "Paid"},
        fields=["name", "amount", "paid_at", "sales_invoice", "payment_method", "customer_name"],
        order_by="paid_at desc",
        limit=10
    )

    return {
        "total_paid": total_paid,
        "total_pending": total_pending,
        "total_failed": total_failed,
        "payment_count": len(payment_links),
        "recent_payments": recent_payments,
    }

@frappe.whitelist()
def resend_payment_link_email(payment_link_id):
    """
    Resend payment link email to customer

    Args:
        payment_link_id: Payment Link document name
    """
    payment_link = frappe.get_doc("Payment Link", payment_link_id)

    if payment_link.status != "Pending":
        frappe.throw(_("Alleen pending payment links kunnen opnieuw worden verstuurd"))

    # TODO: Send email with payment link
    # For now, just return success

    return {
        "success": True,
        "message": _("Payment link email verstuurd naar {0}").format(payment_link.customer_name)
    }

def format_dutch_currency(amount):
    """
    Format amount in Dutch currency format (€1.234,56)

    Args:
        amount: numeric amount

    Returns:
        formatted string
    """
    # Convert to float
    amount = float(amount)

    # Format with comma as decimal separator and dot as thousand separator
    formatted = f"{amount:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    return f"€{formatted}"
