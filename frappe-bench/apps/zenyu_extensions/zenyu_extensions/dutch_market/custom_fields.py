"""
Custom Fields for Dutch Market features
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def add_dutch_fields_to_crm_organization():
    """
    Add Dutch market specific fields to CRM Organization DocType
    """
    custom_fields = {
        "CRM Organization": [
            {
                "fieldname": "kvk_section",
                "label": "KvK Gegevens",
                "fieldtype": "Section Break",
                "insert_after": "organization_name",
                "collapsible": 0
            },
            {
                "fieldname": "kvk_number",
                "label": "KvK Nummer",
                "fieldtype": "Data",
                "insert_after": "kvk_section",
                "length": 8,
                "unique": 1,
                "description": "8-cijferig KvK nummer"
            },
            {
                "fieldname": "legal_form",
                "label": "Rechtsvorm",
                "fieldtype": "Select",
                "insert_after": "kvk_number",
                "options": "\nBV\nNV\nVOF\nEenmanszaak\nStichting\nVereniging\nCoöperatie\nMaatschap"
            },
            {
                "fieldname": "column_break_kvk",
                "fieldtype": "Column Break",
                "insert_after": "legal_form"
            },
            {
                "fieldname": "btw_number",
                "label": "BTW Nummer",
                "fieldtype": "Data",
                "insert_after": "column_break_kvk",
                "description": "Bijvoorbeeld: NL123456789B01"
            },
            {
                "fieldname": "iban",
                "label": "IBAN",
                "fieldtype": "Data",
                "insert_after": "btw_number",
                "description": "Nederlands bankrekeningnummer"
            }
        ]
    }

    create_custom_fields(custom_fields, update=True)
    frappe.db.commit()
    print("✓ Dutch fields added to CRM Organization")

def execute():
    """Execute the custom fields creation"""
    add_dutch_fields_to_crm_organization()
