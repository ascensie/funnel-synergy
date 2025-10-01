import json
import frappe

def create_zenyu_quote_layout():
    """Create Side Panel layout for Zenyu Quote"""
    layout = [
        {
            "label": "Klantinformatie",
            "columns": [
                {
                    "fields": ["customer", "contact_person", "customer_name"]
                }
            ]
        },
        {
            "label": "Offerte Details",
            "columns": [
                {
                    "fields": ["quote_date", "valid_till", "status"]
                }
            ]
        },
        {
            "label": "Producten",
            "columns": [
                {
                    "fields": ["items"]
                }
            ]
        },
        {
            "label": "Totalen",
            "columns": [
                {
                    "fields": ["net_total", "btw_0", "btw_9", "btw_21", "total_btw", "grand_total"]
                }
            ]
        }
    ]

    # Check if exists
    if frappe.db.exists("CRM Fields Layout", {"dt": "Zenyu Quote", "type": "Side Panel"}):
        doc = frappe.get_doc("CRM Fields Layout", {"dt": "Zenyu Quote", "type": "Side Panel"})
    else:
        doc = frappe.new_doc("CRM Fields Layout")
        doc.dt = "Zenyu Quote"
        doc.type = "Side Panel"

    doc.layout = json.dumps(layout)
    doc.flags.ignore_validate = True
    doc.flags.ignore_mandatory = True
    doc.save(ignore_permissions=True)
    print(f"✓ Created layout for Zenyu Quote")

def create_zenyu_invoice_layout():
    """Create Side Panel layout for Zenyu Invoice"""
    layout = [
        {
            "label": "Klantinformatie",
            "columns": [
                {
                    "fields": ["customer", "contact_person", "customer_name"]
                }
            ]
        },
        {
            "label": "Factuur Details",
            "columns": [
                {
                    "fields": ["invoice_date", "due_date", "payment_terms", "status", "payment_status"]
                }
            ]
        },
        {
            "label": "Producten",
            "columns": [
                {
                    "fields": ["items"]
                }
            ]
        },
        {
            "label": "Totalen",
            "columns": [
                {
                    "fields": ["net_total", "btw_0", "btw_9", "btw_21", "total_btw", "grand_total", "paid_amount", "outstanding_amount"]
                }
            ]
        },
        {
            "label": "Betaling",
            "columns": [
                {
                    "fields": ["payment_link", "payment_url", "payment_method", "paid_at"]
                }
            ]
        }
    ]

    # Check if exists
    if frappe.db.exists("CRM Fields Layout", {"dt": "Zenyu Invoice", "type": "Side Panel"}):
        doc = frappe.get_doc("CRM Fields Layout", {"dt": "Zenyu Invoice", "type": "Side Panel"})
    else:
        doc = frappe.new_doc("CRM Fields Layout")
        doc.dt = "Zenyu Invoice"
        doc.type = "Side Panel"

    doc.layout = json.dumps(layout)
    doc.flags.ignore_validate = True
    doc.flags.ignore_mandatory = True
    doc.save(ignore_permissions=True)
    print(f"✓ Created layout for Zenyu Invoice")

def create_zenyu_product_layout():
    """Create Side Panel layout for Zenyu Product"""
    layout = [
        {
            "label": "Basisinformatie",
            "columns": [
                {
                    "fields": ["product_code", "product_name", "category", "is_active"]
                }
            ]
        },
        {
            "label": "Details",
            "columns": [
                {
                    "fields": ["description", "unit_of_measure"]
                }
            ]
        },
        {
            "label": "Prijzen & BTW",
            "columns": [
                {
                    "fields": ["standard_rate", "default_btw_rate"]
                }
            ]
        }
    ]

    # Check if exists
    if frappe.db.exists("CRM Fields Layout", {"dt": "Zenyu Product", "type": "Side Panel"}):
        doc = frappe.get_doc("CRM Fields Layout", {"dt": "Zenyu Product", "type": "Side Panel"})
    else:
        doc = frappe.new_doc("CRM Fields Layout")
        doc.dt = "Zenyu Product"
        doc.type = "Side Panel"

    doc.layout = json.dumps(layout)
    doc.flags.ignore_validate = True
    doc.flags.ignore_mandatory = True
    doc.save(ignore_permissions=True)
    print(f"✓ Created layout for Zenyu Product")

def execute():
    """Main execution"""
    print("\n🚀 Creating CRM Fields Layouts...\n")

    create_zenyu_quote_layout()
    create_zenyu_invoice_layout()
    create_zenyu_product_layout()

    frappe.db.commit()
    print("\n✅ All layouts created successfully!\n")
