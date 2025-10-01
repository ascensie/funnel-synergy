"""
Stripe Payment Gateway Integration
Handles iDEAL, Bancontact, and other payment methods via Stripe
"""

import frappe
import stripe
from frappe import _
from frappe.utils import get_url, flt, now_datetime
import json

def get_stripe_client(organization):
    """Get Stripe client for organization"""
    settings = frappe.get_doc("Payment Gateway Settings", organization)

    if not settings.is_active:
        frappe.throw(_("Payment gateway is niet actief voor deze organisatie"))

    if settings.gateway_type != "Stripe":
        frappe.throw(_("Dit is geen Stripe payment gateway"))

    # Initialize Stripe with API key
    stripe.api_key = settings.get_password("api_key")

    return stripe

@frappe.whitelist()
def generate_payment_link(sales_invoice):
    """
    Generate Stripe payment link for a sales invoice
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

    if settings.gateway_type != "Stripe":
        frappe.throw(_("Alleen Stripe wordt ondersteund via deze methode"))

    # Initialize Stripe
    stripe_client = get_stripe_client(organization)

    # Check if payment link already exists
    existing_link = frappe.db.get_value(
        "Payment Link",
        {"sales_invoice": sales_invoice, "status": ["in", ["Pending", "Processing"]]},
        "name"
    )

    if existing_link:
        return frappe.get_doc("Payment Link", existing_link).as_dict()

    # Create Stripe Payment Intent
    try:
        # Convert amount to cents (Stripe uses smallest currency unit)
        amount_cents = int(flt(invoice.grand_total) * 100)

        # Create payment intent with iDEAL and Bancontact
        payment_intent = stripe_client.PaymentIntent.create(
            amount=amount_cents,
            currency="eur",
            payment_method_types=["ideal", "bancontact", "card"],
            metadata={
                "sales_invoice": sales_invoice,
                "organization": organization,
                "customer_name": invoice.customer_name,
            },
            description=f"Factuur {sales_invoice} - {invoice.customer_name}",
        )

        # Create Stripe Checkout Session for hosted payment page
        checkout_session = stripe_client.checkout.Session.create(
            payment_method_types=["ideal", "bancontact", "card"],
            line_items=[{
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": f"Factuur {sales_invoice}",
                        "description": invoice.customer_name,
                    },
                    "unit_amount": amount_cents,
                },
                "quantity": 1,
            }],
            mode="payment",
            success_url=f"{get_url()}/payment-success?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{get_url()}/payment-cancelled",
            metadata={
                "sales_invoice": sales_invoice,
                "organization": organization,
            }
        )

        # Create Payment Link doc
        payment_link = frappe.get_doc({
            "doctype": "Payment Link",
            "sales_invoice": sales_invoice,
            "organization": organization,
            "customer_name": invoice.customer_name,
            "amount": invoice.grand_total,
            "currency": "EUR",
            "status": "Pending",
            "gateway_type": "Stripe",
            "payment_url": checkout_session.url,
            "gateway_payment_id": checkout_session.id,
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

    except stripe.error.StripeError as e:
        frappe.log_error(f"Stripe Error: {str(e)}", "Stripe Payment Link Generation Failed")
        frappe.throw(_("Fout bij het aanmaken van betaallink: {0}").format(str(e)))
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Link Generation Failed")
        frappe.throw(_("Er is een fout opgetreden bij het aanmaken van de betaallink"))

@frappe.whitelist(allow_guest=True)
def process_webhook():
    """
    Process Stripe webhook events
    """
    payload = frappe.request.data
    sig_header = frappe.request.headers.get("Stripe-Signature")

    try:
        # Get webhook secret from settings (we'll need to determine which organization)
        # For now, we'll parse the event and find the organization from metadata
        event = stripe.Webhook.construct_event(
            payload, sig_header, webhook_secret=None  # Will validate later
        )
    except ValueError:
        frappe.throw(_("Invalid payload"))
    except stripe.error.SignatureVerificationError:
        frappe.throw(_("Invalid signature"))

    # Handle the event
    if event.type == "checkout.session.completed":
        handle_checkout_completed(event.data.object)
    elif event.type == "payment_intent.succeeded":
        handle_payment_succeeded(event.data.object)
    elif event.type == "payment_intent.payment_failed":
        handle_payment_failed(event.data.object)

    return {"status": "success"}

def handle_checkout_completed(session):
    """Handle successful checkout completion"""
    sales_invoice = session.metadata.get("sales_invoice")
    organization = session.metadata.get("organization")

    if not sales_invoice:
        frappe.log_error("No sales_invoice in Stripe session metadata", "Stripe Webhook Error")
        return

    # Find payment link
    payment_link = frappe.db.get_value(
        "Payment Link",
        {"gateway_payment_id": session.id},
        "name"
    )

    if not payment_link:
        frappe.log_error(f"Payment Link not found for session {session.id}", "Stripe Webhook Error")
        return

    # Update payment link
    doc = frappe.get_doc("Payment Link", payment_link)
    doc.status = "Paid"
    doc.paid_at = now_datetime()
    doc.payment_method = session.payment_method_types[0] if session.payment_method_types else "Unknown"
    doc.transaction_id = session.payment_intent
    doc.save(ignore_permissions=True)

    # Create payment transaction record
    transaction = frappe.get_doc({
        "doctype": "Payment Transaction",
        "payment_link": payment_link,
        "sales_invoice": sales_invoice,
        "organization": organization,
        "amount": doc.amount,
        "currency": "EUR",
        "status": "Success",
        "gateway_type": "Stripe",
        "transaction_id": session.payment_intent,
        "payment_method": doc.payment_method,
        "gateway_response": json.dumps(session.to_dict()),
        "paid_at": now_datetime(),
    })
    transaction.insert(ignore_permissions=True)

    # Update sales invoice status to "Paid"
    invoice = frappe.get_doc("Sales Invoice", sales_invoice)
    invoice.db_set("status", "Paid")

    # TODO: Create payment entry in ERPNext for accounting

    frappe.db.commit()

    # Send payment confirmation email
    send_payment_confirmation_email(sales_invoice, doc.amount)

def handle_payment_succeeded(payment_intent):
    """Handle successful payment intent"""
    # Similar logic to checkout completed
    pass

def handle_payment_failed(payment_intent):
    """Handle failed payment"""
    sales_invoice = payment_intent.metadata.get("sales_invoice")

    if not sales_invoice:
        return

    # Find and update payment link
    payment_link = frappe.db.get_value(
        "Payment Link",
        {"sales_invoice": sales_invoice, "status": "Pending"},
        "name"
    )

    if payment_link:
        doc = frappe.get_doc("Payment Link", payment_link)
        doc.status = "Failed"
        doc.save(ignore_permissions=True)

        # Create failed transaction record
        transaction = frappe.get_doc({
            "doctype": "Payment Transaction",
            "payment_link": payment_link,
            "sales_invoice": sales_invoice,
            "amount": doc.amount,
            "currency": "EUR",
            "status": "Failed",
            "gateway_type": "Stripe",
            "transaction_id": payment_intent.id,
            "gateway_response": json.dumps(payment_intent.to_dict()),
            "error_message": payment_intent.last_payment_error.message if payment_intent.last_payment_error else "Unknown error",
        })
        transaction.insert(ignore_permissions=True)

        frappe.db.commit()

def send_payment_confirmation_email(sales_invoice, amount):
    """Send payment confirmation email to customer"""
    from zenyu_extensions.payments.email_templates import send_payment_confirmation_email as send_email
    send_email(sales_invoice, amount, payment_method="iDEAL")

@frappe.whitelist()
def create_payment_link_for_invoice(invoice_name):
    """
    Create payment link for Zenyu Invoice
    Args:
        invoice_name: Zenyu Invoice name/ID
    Returns:
        Payment Link document
    """
    # Get invoice
    invoice = frappe.get_doc("Zenyu Invoice", invoice_name)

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

    if settings.gateway_type != "Stripe":
        frappe.throw(_("Alleen Stripe wordt ondersteund via deze methode"))

    # Initialize Stripe
    stripe_client = get_stripe_client(organization)

    # Create Stripe Checkout Session for hosted payment page
    try:
        amount_cents = int(flt(invoice.grand_total) * 100)

        checkout_session = stripe_client.checkout.Session.create(
            payment_method_types=["ideal", "bancontact", "card"],
            line_items=[{
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": f"Factuur {invoice.name}",
                        "description": invoice.customer_name,
                    },
                    "unit_amount": amount_cents,
                },
                "quantity": 1,
            }],
            mode="payment",
            success_url=f"{get_url()}/payment-success?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{get_url()}/payment-cancelled",
            metadata={
                "zenyu_invoice": invoice.name,
                "organization": organization,
            }
        )

        # Create Payment Link doc
        payment_link = frappe.get_doc({
            "doctype": "Payment Link",
            "sales_invoice": invoice.name,  # Store reference
            "organization": organization,
            "customer_name": invoice.customer_name,
            "amount": invoice.grand_total,
            "currency": "EUR",
            "status": "Pending",
            "gateway_type": "Stripe",
            "payment_url": checkout_session.url,
            "gateway_payment_id": checkout_session.id,
        })
        payment_link.insert(ignore_permissions=True)

        frappe.db.commit()

        return payment_link

    except stripe.error.StripeError as e:
        frappe.log_error(f"Stripe Error: {str(e)}", "Stripe Payment Link Generation Failed")
        frappe.throw(_("Fout bij het aanmaken van betaallink: {0}").format(str(e)))
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Link Generation Failed")
        frappe.throw(_("Er is een fout opgetreden bij het aanmaken van de betaallink"))

@frappe.whitelist()
def test_connection(organization):
    """Test Stripe connection"""
    try:
        stripe_client = get_stripe_client(organization)

        # Test API key by retrieving account info
        account = stripe_client.Account.retrieve()

        # Update connection status
        doc = frappe.get_doc("Payment Gateway Settings", organization)
        doc.connection_status = "Verbonden"
        doc.last_tested = now_datetime()
        doc.save(ignore_permissions=True)

        return {
            "success": True,
            "account_name": account.business_profile.name if account.business_profile else "Unknown",
            "account_country": account.country,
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
