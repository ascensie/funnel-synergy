"""
Unified Webhook Handler for all Payment Gateways
Automatically detects gateway type and routes to appropriate handler
"""

import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def process_webhook():
    """
    Unified webhook endpoint that detects gateway and routes appropriately
    """
    # Detect gateway from headers or request data
    stripe_signature = frappe.request.headers.get("Stripe-Signature")
    mollie_id = frappe.form_dict.get("id")

    try:
        if stripe_signature:
            # Stripe webhook
            from zenyu_extensions.payments import stripe_integration
            return stripe_integration.process_webhook()
        elif mollie_id:
            # Mollie webhook
            from zenyu_extensions.payments import mollie_integration
            return mollie_integration.process_webhook()
        else:
            frappe.log_error("Unknown webhook source", "Webhook Handler Error")
            return {"status": "error", "message": "Unknown webhook source"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Webhook Processing Failed")
        return {"status": "error", "message": str(e)}
