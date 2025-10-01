"""
API endpoints for Quotation management
"""

import frappe
from frappe import _


@frappe.whitelist()
def create_quotation(party_name, valid_till, items, taxes):
    """
    Create a new Quotation

    Args:
        party_name: Customer name
        valid_till: Valid till date (YYYY-MM-DD)
        items: List of item dicts with description, qty, rate, amount
        taxes: List of tax dicts with charge_type, account_head, description, rate, tax_amount

    Returns:
        dict: Created quotation document
    """
    try:
        # Create Quotation document
        quotation = frappe.get_doc({
            "doctype": "Quotation",
            "party_name": party_name,
            "quotation_to": "Customer",
            "valid_till": valid_till,
            "items": [],
            "taxes": []
        })

        # Add items
        for item in items:
            quotation.append("items", {
                "item_name": item.get("item_name"),
                "description": item.get("description"),
                "qty": item.get("qty", 1),
                "rate": item.get("rate", 0),
                "amount": item.get("amount", 0)
            })

        # Add taxes
        for tax in taxes:
            quotation.append("taxes", {
                "charge_type": tax.get("charge_type"),
                "account_head": tax.get("account_head"),
                "description": tax.get("description"),
                "rate": tax.get("rate", 0),
                "tax_amount": tax.get("tax_amount", 0)
            })

        # Insert and save
        quotation.insert()
        frappe.db.commit()

        return quotation.as_dict()

    except Exception as e:
        frappe.log_error(f"Failed to create quotation: {str(e)}")
        frappe.throw(_("Fout bij aanmaken offerte: {0}").format(str(e)))


@frappe.whitelist()
def submit_quotation(quotation_name):
    """
    Submit a quotation

    Args:
        quotation_name: Name of the quotation to submit

    Returns:
        dict: Updated quotation document
    """
    try:
        quotation = frappe.get_doc("Quotation", quotation_name)
        quotation.submit()
        frappe.db.commit()

        return quotation.as_dict()

    except Exception as e:
        frappe.log_error(f"Failed to submit quotation: {str(e)}")
        frappe.throw(_("Fout bij verzenden offerte: {0}").format(str(e)))
