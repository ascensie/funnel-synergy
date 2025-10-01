"""
Email Templates for Payment and Invoice Communications
Dutch-formatted emails with payment links
"""

import frappe
from frappe import _
from frappe.utils import get_url, format_datetime
from frappe.core.doctype.communication.email import make

def format_dutch_currency(amount):
    """Format amount in Dutch currency format (€1.234,56)"""
    amount = float(amount)
    formatted = f"{amount:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"€{formatted}"

def format_dutch_date(date_string):
    """Format date in Dutch format (01-10-2025)"""
    if not date_string:
        return ""
    try:
        return format_datetime(date_string, "dd-MM-yyyy")
    except:
        return str(date_string)

def send_invoice_with_payment_link(sales_invoice, payment_link_doc):
    """
    Send invoice email with payment link to customer

    Args:
        sales_invoice: Sales Invoice document name
        payment_link_doc: Payment Link document
    """
    invoice = frappe.get_doc("Sales Invoice", sales_invoice)

    # Get customer email
    customer_email = frappe.db.get_value("CRM Organization", invoice.customer, "email_id")

    if not customer_email:
        frappe.throw(_("Geen email adres gevonden voor klant {0}").format(invoice.customer_name))

    # Get organization details for sender
    organization = frappe.db.get_value(
        "Payment Gateway Settings",
        {"organization": invoice.customer},
        "organization"
    )

    # Generate email subject
    subject = f"Factuur {invoice.name} - {invoice.customer_name}"

    # Generate email body
    message = get_invoice_email_template(invoice, payment_link_doc)

    # Send email
    try:
        make(
            recipients=customer_email,
            subject=subject,
            content=message,
            doctype="Sales Invoice",
            name=invoice.name,
            send_email=True,
        )

        frappe.msgprint(_("Factuur email verstuurd naar {0}").format(customer_email))
        return True
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Invoice Email Send Failed")
        frappe.throw(_("Fout bij het versturen van email: {0}").format(str(e)))

def get_invoice_email_template(invoice, payment_link):
    """
    Generate HTML email template for invoice with payment link
    """
    amount_formatted = format_dutch_currency(invoice.grand_total)
    due_date_formatted = format_dutch_date(invoice.due_date)

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 10px 10px 0 0;
                text-align: center;
            }}
            .header h1 {{
                margin: 0;
                font-size: 28px;
            }}
            .content {{
                background: #ffffff;
                padding: 30px;
                border: 1px solid #e0e0e0;
            }}
            .invoice-details {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 8px;
                margin: 20px 0;
            }}
            .invoice-details table {{
                width: 100%;
                border-collapse: collapse;
            }}
            .invoice-details td {{
                padding: 8px 0;
            }}
            .invoice-details td:first-child {{
                font-weight: 600;
                color: #666;
            }}
            .amount {{
                font-size: 32px;
                font-weight: bold;
                color: #667eea;
                text-align: center;
                margin: 20px 0;
            }}
            .payment-button {{
                display: block;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-align: center;
                padding: 15px 30px;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 18px;
                margin: 30px 0;
                transition: transform 0.2s;
            }}
            .payment-button:hover {{
                transform: scale(1.05);
            }}
            .qr-code {{
                text-align: center;
                margin: 20px 0;
            }}
            .qr-code img {{
                max-width: 200px;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px;
            }}
            .footer {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 0 0 10px 10px;
                text-align: center;
                color: #666;
                font-size: 14px;
            }}
            .alert {{
                background: #fff3cd;
                border: 1px solid #ffc107;
                padding: 15px;
                border-radius: 8px;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>💶 Factuur Ontvangen</h1>
        </div>

        <div class="content">
            <p>Beste {invoice.customer_name},</p>

            <p>Hierbij ontvangt u factuur <strong>{invoice.name}</strong>.</p>

            <div class="invoice-details">
                <table>
                    <tr>
                        <td>Factuurnummer:</td>
                        <td>{invoice.name}</td>
                    </tr>
                    <tr>
                        <td>Factuurdatum:</td>
                        <td>{format_dutch_date(invoice.posting_date)}</td>
                    </tr>
                    <tr>
                        <td>Vervaldatum:</td>
                        <td>{due_date_formatted}</td>
                    </tr>
                    <tr>
                        <td>BTW nummer:</td>
                        <td>{invoice.customer_tax_id or "Niet opgegeven"}</td>
                    </tr>
                </table>
            </div>

            <div class="amount">
                {amount_formatted}
            </div>

            <div class="alert">
                <strong>⚡ Snel en veilig betalen</strong><br>
                Betaal direct via iDEAL, Bancontact of creditcard
            </div>

            <a href="{payment_link.payment_url}" class="payment-button">
                💳 Betaal Nu
            </a>

            <p style="text-align: center; color: #666; font-size: 14px;">
                Of scan de QR code met uw banking app:
            </p>

            <div class="qr-code">
                <img src="{payment_link.qr_code or ''}" alt="QR Code voor betaling" />
            </div>

            <p style="text-align: center; color: #666; font-size: 14px;">
                Betaallink: <br>
                <a href="{payment_link.payment_url}" style="word-break: break-all;">{payment_link.payment_url}</a>
            </p>

            <hr style="border: none; border-top: 1px solid #e0e0e0; margin: 30px 0;">

            <p style="color: #666; font-size: 14px;">
                <strong>Betalingsvoorwaarden:</strong><br>
                Gelieve het verschuldigde bedrag binnen {format_dutch_date(invoice.due_date)} te voldoen.
                Bij vragen over deze factuur kunt u contact met ons opnemen.
            </p>

            <p>Met vriendelijke groet,<br>
            <strong>{frappe.defaults.get_user_default("Company") or "Uw bedrijf"}</strong></p>
        </div>

        <div class="footer">
            <p>
                Deze factuur is automatisch gegenereerd via Zenyu<br>
                <small>Powered by Zenyu - All-in-one Business Management</small>
            </p>
        </div>
    </body>
    </html>
    """

    return html

def send_payment_confirmation_email(sales_invoice, amount, payment_method="iDEAL"):
    """
    Send payment confirmation email to customer

    Args:
        sales_invoice: Sales Invoice document name
        amount: Paid amount
        payment_method: Payment method used
    """
    invoice = frappe.get_doc("Sales Invoice", sales_invoice)

    # Get customer email
    customer_email = frappe.db.get_value("CRM Organization", invoice.customer, "email_id")

    if not customer_email:
        return

    # Generate email subject
    subject = f"Betaling ontvangen - Factuur {invoice.name}"

    # Generate email body
    message = get_payment_confirmation_template(invoice, amount, payment_method)

    # Send email
    try:
        make(
            recipients=customer_email,
            subject=subject,
            content=message,
            doctype="Sales Invoice",
            name=invoice.name,
            send_email=True,
        )

        return True
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Confirmation Email Failed")
        return False

def get_payment_confirmation_template(invoice, amount, payment_method):
    """
    Generate HTML email template for payment confirmation
    """
    amount_formatted = format_dutch_currency(amount)
    paid_date = format_dutch_date(frappe.utils.now())

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #10b981 0%, #059669 100%);
                color: white;
                padding: 30px;
                border-radius: 10px 10px 0 0;
                text-align: center;
            }}
            .header h1 {{
                margin: 0;
                font-size: 28px;
            }}
            .checkmark {{
                font-size: 64px;
                margin: 20px 0;
            }}
            .content {{
                background: #ffffff;
                padding: 30px;
                border: 1px solid #e0e0e0;
            }}
            .payment-details {{
                background: #f0fdf4;
                border: 2px solid #10b981;
                padding: 20px;
                border-radius: 8px;
                margin: 20px 0;
            }}
            .payment-details table {{
                width: 100%;
                border-collapse: collapse;
            }}
            .payment-details td {{
                padding: 8px 0;
            }}
            .payment-details td:first-child {{
                font-weight: 600;
                color: #666;
            }}
            .amount {{
                font-size: 32px;
                font-weight: bold;
                color: #10b981;
                text-align: center;
                margin: 20px 0;
            }}
            .footer {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 0 0 10px 10px;
                text-align: center;
                color: #666;
                font-size: 14px;
            }}
            .success-badge {{
                background: #10b981;
                color: white;
                padding: 8px 16px;
                border-radius: 20px;
                display: inline-block;
                font-weight: bold;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <div class="checkmark">✓</div>
            <h1>Betaling Ontvangen!</h1>
        </div>

        <div class="content">
            <p>Beste {invoice.customer_name},</p>

            <p>Hartelijk dank voor uw betaling! We hebben uw betaling succesvol ontvangen.</p>

            <div class="payment-details">
                <table>
                    <tr>
                        <td>Factuurnummer:</td>
                        <td><strong>{invoice.name}</strong></td>
                    </tr>
                    <tr>
                        <td>Betaald bedrag:</td>
                        <td><strong>{amount_formatted}</strong></td>
                    </tr>
                    <tr>
                        <td>Betaalmethode:</td>
                        <td>{payment_method}</td>
                    </tr>
                    <tr>
                        <td>Betaaldatum:</td>
                        <td>{paid_date}</td>
                    </tr>
                </table>
            </div>

            <p style="text-align: center;">
                <span class="success-badge">✓ BETAALD</span>
            </p>

            <hr style="border: none; border-top: 1px solid #e0e0e0; margin: 30px 0;">

            <p style="color: #666; font-size: 14px;">
                <strong>Wat gebeurt er nu?</strong><br>
                Uw factuur is nu volledig voldaan. U ontvangt een aparte email met de betaalde factuur als PDF bijlage.
                Voor vragen over deze betaling kunt u altijd contact met ons opnemen.
            </p>

            <p>Met vriendelijke groet,<br>
            <strong>{frappe.defaults.get_user_default("Company") or "Uw bedrijf"}</strong></p>
        </div>

        <div class="footer">
            <p>
                Deze bevestiging is automatisch gegenereerd via Zenyu<br>
                <small>Powered by Zenyu - All-in-one Business Management</small>
            </p>
        </div>
    </body>
    </html>
    """

    return html

def send_payment_reminder_email(sales_invoice):
    """
    Send payment reminder email for overdue invoice

    Args:
        sales_invoice: Sales Invoice document name
    """
    invoice = frappe.get_doc("Sales Invoice", sales_invoice)

    # Only send for overdue invoices
    from frappe.utils import getdate, nowdate
    if getdate(invoice.due_date) >= getdate(nowdate()):
        return

    # Get customer email
    customer_email = frappe.db.get_value("CRM Organization", invoice.customer, "email_id")

    if not customer_email:
        return

    # Get payment link
    payment_link = frappe.db.get_value(
        "Payment Link",
        {"sales_invoice": sales_invoice, "status": "Pending"},
        "name"
    )

    if not payment_link:
        return

    payment_link_doc = frappe.get_doc("Payment Link", payment_link)

    # Generate email subject
    days_overdue = (getdate(nowdate()) - getdate(invoice.due_date)).days
    subject = f"Herinnering: Factuur {invoice.name} - {days_overdue} dagen over vervaldatum"

    # Generate email body
    message = get_payment_reminder_template(invoice, payment_link_doc, days_overdue)

    # Send email
    try:
        make(
            recipients=customer_email,
            subject=subject,
            content=message,
            doctype="Sales Invoice",
            name=invoice.name,
            send_email=True,
        )

        frappe.msgprint(_("Betalingsherinnering verstuurd naar {0}").format(customer_email))
        return True
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Reminder Email Failed")
        return False

def get_payment_reminder_template(invoice, payment_link, days_overdue):
    """
    Generate HTML email template for payment reminder
    """
    amount_formatted = format_dutch_currency(invoice.grand_total)
    due_date_formatted = format_dutch_date(invoice.due_date)

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
                color: white;
                padding: 30px;
                border-radius: 10px 10px 0 0;
                text-align: center;
            }}
            .header h1 {{
                margin: 0;
                font-size: 28px;
            }}
            .content {{
                background: #ffffff;
                padding: 30px;
                border: 1px solid #e0e0e0;
            }}
            .alert {{
                background: #fef3c7;
                border: 2px solid #f59e0b;
                padding: 20px;
                border-radius: 8px;
                margin: 20px 0;
                text-align: center;
            }}
            .alert strong {{
                color: #d97706;
                font-size: 18px;
            }}
            .payment-button {{
                display: block;
                background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
                color: white;
                text-align: center;
                padding: 15px 30px;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 18px;
                margin: 30px 0;
            }}
            .footer {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 0 0 10px 10px;
                text-align: center;
                color: #666;
                font-size: 14px;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>⏰ Betalingsherinnering</h1>
        </div>

        <div class="content">
            <p>Beste {invoice.customer_name},</p>

            <p>Dit is een vriendelijke herinnering dat factuur <strong>{invoice.name}</strong> nog niet is voldaan.</p>

            <div class="alert">
                <strong>⚠️ Vervaldatum: {due_date_formatted}</strong><br>
                <span style="font-size: 14px;">({days_overdue} dagen geleden)</span>
            </div>

            <p style="text-align: center; font-size: 24px; margin: 30px 0;">
                Openstaand bedrag: <strong style="color: #f59e0b;">{amount_formatted}</strong>
            </p>

            <p>Mocht u deze betaling nog niet hebben verricht, dan verzoeken wij u vriendelijk om dit zo spoedig mogelijk te doen.</p>

            <a href="{payment_link.payment_url}" class="payment-button">
                💳 Betaal Nu
            </a>

            <hr style="border: none; border-top: 1px solid #e0e0e0; margin: 30px 0;">

            <p style="color: #666; font-size: 14px;">
                <strong>Heeft u deze factuur al betaald?</strong><br>
                Dan kunt u deze herinnering negeren. Het kan zijn dat uw betaling nog in verwerking is.
                Bij vragen kunt u altijd contact met ons opnemen.
            </p>

            <p>Met vriendelijke groet,<br>
            <strong>{frappe.defaults.get_user_default("Company") or "Uw bedrijf"}</strong></p>
        </div>

        <div class="footer">
            <p>
                Deze herinnering is automatisch gegenereerd via Zenyu<br>
                <small>Powered by Zenyu - All-in-one Business Management</small>
            </p>
        </div>
    </body>
    </html>
    """

    return html

@frappe.whitelist()
def send_invoice_email(sales_invoice, payment_link_id):
    """
    Whitelist method to send invoice email from UI
    """
    payment_link_doc = frappe.get_doc("Payment Link", payment_link_id)
    return send_invoice_with_payment_link(sales_invoice, payment_link_doc)

@frappe.whitelist()
def send_reminder_email(sales_invoice):
    """
    Whitelist method to send payment reminder from UI
    """
    return send_payment_reminder_email(sales_invoice)
