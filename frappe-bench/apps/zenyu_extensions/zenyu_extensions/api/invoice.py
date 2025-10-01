"""
API endpoints for Sales Invoice management
"""

import frappe
from frappe import _
from zenyu_extensions.payment_gateway.payment_utils import create_payment_link


@frappe.whitelist()
def create_invoice(customer, posting_date, due_date, items, taxes, auto_generate_payment_link=False):
    """
    Create a new Sales Invoice

    Args:
        customer: Customer name
        posting_date: Invoice date (YYYY-MM-DD)
        due_date: Payment due date (YYYY-MM-DD)
        items: List of item dicts with description, qty, rate, amount
        taxes: List of tax dicts with charge_type, account_head, description, rate, tax_amount
        auto_generate_payment_link: Whether to generate payment link automatically

    Returns:
        dict: Created invoice document
    """
    try:
        # Create Sales Invoice document
        invoice = frappe.get_doc({
            "doctype": "Sales Invoice",
            "customer": customer,
            "posting_date": posting_date,
            "due_date": due_date,
            "items": [],
            "taxes": []
        })

        # Add items
        for item in items:
            invoice.append("items", {
                "item_name": item.get("item_name"),
                "description": item.get("description"),
                "qty": item.get("qty", 1),
                "rate": item.get("rate", 0),
                "amount": item.get("amount", 0)
            })

        # Add taxes
        for tax in taxes:
            invoice.append("taxes", {
                "charge_type": tax.get("charge_type"),
                "account_head": tax.get("account_head"),
                "description": tax.get("description"),
                "rate": tax.get("rate", 0),
                "tax_amount": tax.get("tax_amount", 0)
            })

        # Insert, submit and save
        invoice.insert()
        invoice.submit()
        frappe.db.commit()

        # Generate payment link if requested
        if auto_generate_payment_link:
            try:
                payment_link = create_payment_link(invoice.name)
                invoice.payment_link = payment_link.get("url")
                invoice.payment_url = payment_link.get("url")
                invoice.save()
                frappe.db.commit()
            except Exception as e:
                frappe.log_error(f"Failed to generate payment link for invoice {invoice.name}: {str(e)}")
                # Don't fail the entire operation if payment link generation fails

        return invoice.as_dict()

    except Exception as e:
        frappe.log_error(f"Failed to create invoice: {str(e)}")
        frappe.throw(_("Fout bij aanmaken factuur: {0}").format(str(e)))


@frappe.whitelist()
def create_invoice_from_quotation(quotation_name, auto_generate_payment_link=False):
    """
    Create a Sales Invoice from a Quotation

    Args:
        quotation_name: Name of the quotation to convert
        auto_generate_payment_link: Whether to generate payment link automatically

    Returns:
        dict: Created invoice document
    """
    try:
        # Get quotation
        quotation = frappe.get_doc("Quotation", quotation_name)

        # Create Sales Invoice from Quotation
        invoice = frappe.get_doc({
            "doctype": "Sales Invoice",
            "customer": quotation.party_name,
            "posting_date": frappe.utils.today(),
            "due_date": frappe.utils.add_days(frappe.utils.today(), 30),
            "items": [],
            "taxes": []
        })

        # Copy items from quotation
        for item in quotation.items:
            invoice.append("items", {
                "item_name": item.item_name,
                "description": item.description,
                "qty": item.qty,
                "rate": item.rate,
                "amount": item.amount
            })

        # Copy taxes from quotation
        for tax in quotation.taxes:
            invoice.append("taxes", {
                "charge_type": tax.charge_type,
                "account_head": tax.account_head,
                "description": tax.description,
                "rate": tax.rate,
                "tax_amount": tax.tax_amount
            })

        # Insert, submit and save
        invoice.insert()
        invoice.submit()
        frappe.db.commit()

        # Generate payment link if requested
        if auto_generate_payment_link:
            try:
                payment_link = create_payment_link(invoice.name)
                invoice.payment_link = payment_link.get("url")
                invoice.payment_url = payment_link.get("url")
                invoice.save()
                frappe.db.commit()
            except Exception as e:
                frappe.log_error(f"Failed to generate payment link for invoice {invoice.name}: {str(e)}")

        return invoice.as_dict()

    except Exception as e:
        frappe.log_error(f"Failed to create invoice from quotation: {str(e)}")
        frappe.throw(_("Fout bij omzetten naar factuur: {0}").format(str(e)))
