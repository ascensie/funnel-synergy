"""
Sales Invoice Extensions
Add custom fields and buttons to ERPNext Sales Invoice for payment integration
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def add_payment_fields_to_sales_invoice():
    """
    Add custom payment fields to Sales Invoice DocType
    """
    custom_fields = {
        "Sales Invoice": [
            {
                "fieldname": "payment_section",
                "label": "Betaling",
                "fieldtype": "Section Break",
                "insert_after": "rounded_total",
                "collapsible": 1
            },
            {
                "fieldname": "payment_link",
                "label": "Payment Link",
                "fieldtype": "Link",
                "options": "Payment Link",
                "insert_after": "payment_section",
                "read_only": 1
            },
            {
                "fieldname": "payment_status",
                "label": "Betalingsstatus",
                "fieldtype": "Select",
                "options": "\nPending\nPaid\nFailed\nExpired\nCancelled",
                "insert_after": "payment_link",
                "read_only": 1
            },
            {
                "fieldname": "payment_method",
                "label": "Betaalmethode",
                "fieldtype": "Select",
                "options": "\niDEAL\nBancontact\nCreditcard\nBankovermaking\nAndere",
                "insert_after": "payment_status",
                "read_only": 1
            },
            {
                "fieldname": "column_break_payment",
                "fieldtype": "Column Break",
                "insert_after": "payment_method"
            },
            {
                "fieldname": "payment_url",
                "label": "Betaallink URL",
                "fieldtype": "Data",
                "insert_after": "column_break_payment",
                "read_only": 1
            },
            {
                "fieldname": "paid_at",
                "label": "Betaald Op",
                "fieldtype": "Datetime",
                "insert_after": "payment_url",
                "read_only": 1
            },
            {
                "fieldname": "transaction_id",
                "label": "Transactie ID",
                "fieldtype": "Data",
                "insert_after": "paid_at",
                "read_only": 1
            }
        ]
    }

    create_custom_fields(custom_fields, update=True)
    frappe.db.commit()
    print("✓ Payment fields added to Sales Invoice")

def execute():
    """Execute the custom fields creation"""
    add_payment_fields_to_sales_invoice()
