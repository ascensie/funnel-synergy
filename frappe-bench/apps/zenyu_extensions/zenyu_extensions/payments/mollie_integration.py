"""
Mollie Payment Gateway Integration
Native Dutch payment provider supporting iDEAL, Bancontact, and more
"""

import frappe
import requests
from frappe import _
from frappe.utils import get_url, flt, now_datetime
import json

MOLLIE_API_URL = "https://api.mollie.com/v2"

def get_mollie_headers(organization):
    """Get Mollie API headers with authorization"""
    settings = frappe.get_doc("Payment Gateway Settings", organization)

    if not settings.is_active:
        frappe.throw(_("Payment gateway is niet actief voor deze organisatie"))

    if settings.gateway_type != "Mollie":
        frappe.throw(_("Dit is geen Mollie payment gateway"))

    api_key = settings.get_password("api_key")

    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

@frappe.whitelist()
def generate_payment_link(sales_invoice):
    """
    Generate Mollie payment link for a sales invoice
    Args:
        sales_invoice: Sales Invoice name/ID
    Returns:
        dict with payment_link_id, payment_url, and qr_code
    """
    # Get sales invoice
    invoice = frappe.get_doc("Sales Invoice", sales_invoice)

    # Get organization's payment gateway settings
    organization = invoice.customer
    settings = frappe.db.get_value(
        "Payment Gateway Settings",
        {"organization": organization, "is_active": 1},
        ["name", "gateway_type", "test_mode"],
        as_dict=True
    )

    if not settings:
        frappe.throw(_("Geen actieve payment gateway gevonden voor deze organisatie"))

    if settings.gateway_type != "Mollie":
        frappe.throw(_("Alleen Mollie wordt ondersteund via deze methode"))

    # Check if payment link already exists
    existing_link = frappe.db.get_value(
        "Payment Link",
        {"sales_invoice": sales_invoice, "status": ["in", ["Pending", "Processing"]]},
        "name"
    )

    if existing_link:
        return frappe.get_doc("Payment Link", existing_link).as_dict()

    # Create Mollie Payment
    try:
        headers = get_mollie_headers(organization)

        # Format amount (Mollie requires 2 decimal places as string)
        amount = f"{flt(invoice.grand_total):.2f}"

        payload = {
            "amount": {
                "currency": "EUR",
                "value": amount
            },
            "description": f"Factuur {sales_invoice} - {invoice.customer_name}",
            "redirectUrl": f"{get_url()}/payment-success?invoice={sales_invoice}",
            "webhookUrl": f"{get_url()}/api/method/zenyu_extensions.payments.mollie_integration.process_webhook",
            "metadata": {
                "sales_invoice": sales_invoice,
                "organization": organization,
                "customer_name": invoice.customer_name,
            },
            "method": ["ideal", "bancontact", "creditcard"]  # Supported payment methods
        }

        response = requests.post(
            f"{MOLLIE_API_URL}/payments",
            headers=headers,
            json=payload
        )

        if response.status_code != 201:
            error_data = response.json()
            frappe.log_error(f"Mollie Error: {json.dumps(error_data)}", "Mollie Payment Creation Failed")
            frappe.throw(_("Fout bij Mollie: {0}").format(error_data.get("detail", "Unknown error")))

        payment_data = response.json()

        # Create Payment Link doc
        payment_link = frappe.get_doc({
            "doctype": "Payment Link",
            "sales_invoice": sales_invoice,
            "organization": organization,
            "customer_name": invoice.customer_name,
            "amount": invoice.grand_total,
            "currency": "EUR",
            "status": "Pending",
            "gateway_type": "Mollie",
            "payment_url": payment_data["_links"]["checkout"]["href"],
            "gateway_payment_id": payment_data["id"],
        })
        payment_link.insert(ignore_permissions=True)

        frappe.db.commit()

        return {
            "success": True,
            "payment_link_id": payment_link.name,
            "payment_url": payment_link.payment_url,
            "qr_code": payment_link.qr_code,
            "amount": payment_link.amount,
            "currency": payment_link.currency,
        }

    except requests.exceptions.RequestException as e:
        frappe.log_error(f"Mollie Request Error: {str(e)}", "Mollie Payment Link Generation Failed")
        frappe.throw(_("Fout bij het verbinden met Mollie: {0}").format(str(e)))
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Link Generation Failed")
        frappe.throw(_("Er is een fout opgetreden bij het aanmaken van de betaallink"))

@frappe.whitelist(allow_guest=True)
def process_webhook():
    """
    Process Mollie webhook events
    Mollie sends payment ID in the request body
    """
    try:
        # Get payment ID from POST body
        payment_id = frappe.form_dict.get("id")

        if not payment_id:
            frappe.throw(_("Geen payment ID ontvangen"))

        # Find payment link
        payment_link_name = frappe.db.get_value(
            "Payment Link",
            {"gateway_payment_id": payment_id},
            "name"
        )

        if not payment_link_name:
            frappe.log_error(f"Payment Link not found for Mollie payment {payment_id}", "Mollie Webhook Error")
            return {"status": "error", "message": "Payment link not found"}

        payment_link = frappe.get_doc("Payment Link", payment_link_name)

        # Get payment gateway settings to retrieve payment details
        headers = get_mollie_headers(payment_link.organization)

        # Fetch payment details from Mollie
        response = requests.get(
            f"{MOLLIE_API_URL}/payments/{payment_id}",
            headers=headers
        )

        if response.status_code != 200:
            frappe.log_error(f"Failed to fetch Mollie payment {payment_id}", "Mollie Webhook Error")
            return {"status": "error"}

        payment_data = response.json()
        status = payment_data["status"]

        # Update payment link based on status
        if status == "paid":
            handle_payment_paid(payment_link, payment_data)
        elif status == "failed":
            handle_payment_failed(payment_link, payment_data)
        elif status == "expired":
            handle_payment_expired(payment_link, payment_data)
        elif status == "canceled":
            handle_payment_cancelled(payment_link, payment_data)

        return {"status": "success"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mollie Webhook Processing Failed")
        return {"status": "error", "message": str(e)}

def handle_payment_paid(payment_link, payment_data):
    """Handle successful payment"""
    payment_link.status = "Paid"
    payment_link.paid_at = now_datetime()
    payment_link.payment_method = payment_data.get("method", "Unknown")
    payment_link.transaction_id = payment_data["id"]
    payment_link.save(ignore_permissions=True)

    # Create payment transaction record
    transaction = frappe.get_doc({
        "doctype": "Payment Transaction",
        "payment_link": payment_link.name,
        "sales_invoice": payment_link.sales_invoice,
        "organization": payment_link.organization,
        "amount": payment_link.amount,
        "currency": "EUR",
        "status": "Success",
        "gateway_type": "Mollie",
        "transaction_id": payment_data["id"],
        "payment_method": payment_data.get("method", "Unknown"),
        "gateway_response": json.dumps(payment_data),
        "paid_at": now_datetime(),
    })
    transaction.insert(ignore_permissions=True)

    # Update sales invoice status to "Paid"
    invoice = frappe.get_doc("Sales Invoice", payment_link.sales_invoice)
    invoice.db_set("status", "Paid")

    frappe.db.commit()

    # Send payment confirmation email
    send_payment_confirmation_email(payment_link.sales_invoice, payment_link.amount)

def handle_payment_failed(payment_link, payment_data):
    """Handle failed payment"""
    payment_link.status = "Failed"
    payment_link.save(ignore_permissions=True)

    # Create failed transaction record
    transaction = frappe.get_doc({
        "doctype": "Payment Transaction",
        "payment_link": payment_link.name,
        "sales_invoice": payment_link.sales_invoice,
        "organization": payment_link.organization,
        "amount": payment_link.amount,
        "currency": "EUR",
        "status": "Failed",
        "gateway_type": "Mollie",
        "transaction_id": payment_data["id"],
        "gateway_response": json.dumps(payment_data),
        "error_message": payment_data.get("details", {}).get("failureReason", "Unknown error"),
    })
    transaction.insert(ignore_permissions=True)

    frappe.db.commit()

def handle_payment_expired(payment_link, payment_data):
    """Handle expired payment"""
    payment_link.status = "Expired"
    payment_link.save(ignore_permissions=True)
    frappe.db.commit()

def handle_payment_cancelled(payment_link, payment_data):
    """Handle cancelled payment"""
    payment_link.status = "Cancelled"
    payment_link.save(ignore_permissions=True)
    frappe.db.commit()

def send_payment_confirmation_email(sales_invoice, amount):
    """Send payment confirmation email to customer"""
    from zenyu_extensions.payments.email_templates import send_payment_confirmation_email as send_email
    send_email(sales_invoice, amount, payment_method="iDEAL")

@frappe.whitelist()
def test_connection(organization):
    """Test Mollie connection"""
    try:
        headers = get_mollie_headers(organization)

        # Test API key by retrieving profile
        response = requests.get(
            f"{MOLLIE_API_URL}/profiles/me",
            headers=headers
        )

        if response.status_code != 200:
            raise Exception("Invalid API key or connection failed")

        profile_data = response.json()

        # Update connection status
        doc = frappe.get_doc("Payment Gateway Settings", organization)
        doc.connection_status = "Verbonden"
        doc.last_tested = now_datetime()
        doc.save(ignore_permissions=True)

        return {
            "success": True,
            "profile_name": profile_data.get("name", "Unknown"),
            "profile_email": profile_data.get("email", "Unknown"),
        }
    except Exception as e:
        doc = frappe.get_doc("Payment Gateway Settings", organization)
        doc.connection_status = "Fout"
        doc.last_tested = now_datetime()
        doc.save(ignore_permissions=True)

        return {
            "success": False,
            "error": str(e)
        }

@frappe.whitelist()
def get_payment_methods(organization):
    """Get available payment methods from Mollie"""
    try:
        headers = get_mollie_headers(organization)

        response = requests.get(
            f"{MOLLIE_API_URL}/methods",
            headers=headers
        )

        if response.status_code != 200:
            frappe.throw(_("Kon payment methods niet ophalen"))

        methods = response.json()

        return {
            "success": True,
            "methods": methods.get("_embedded", {}).get("methods", [])
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
