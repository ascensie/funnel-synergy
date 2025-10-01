#!/usr/bin/env python3
"""
Setup CRM Fields Layout for Zenyu DocTypes
"""

import frappe
from frappe import _

def create_field_layout(doctype, sections):
    """Create or update CRM Fields Layout for a DocType"""

    # Check if layout already exists
    existing = frappe.db.exists("CRM Fields Layout", {"dt": doctype})

    if existing:
        print(f"Deleting existing layout for {doctype}")
        frappe.delete_doc("CRM Fields Layout", existing, force=True)

    # Create new layout
    layout = frappe.get_doc({
        "doctype": "CRM Fields Layout",
        "dt": doctype,
        "sections": sections
    })

    layout.insert(ignore_permissions=True)
    print(f"✓ Created CRM Fields Layout for {doctype}")

    return layout

def setup_zenyu_quote_layout():
    """Setup field layout for Zenyu Quote"""
    sections = [
        {
            "label": "Klantinformatie",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "customer", "label": "Klant"},
                        {"fieldname": "contact_person", "label": "Contactpersoon"},
                        {"fieldname": "customer_name", "label": "Klantnaam"},
                    ]
                }
            ]
        },
        {
            "label": "Offerte Details",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "quote_date", "label": "Offerte Datum"},
                        {"fieldname": "valid_till", "label": "Geldig Tot"},
                        {"fieldname": "status", "label": "Status"},
                    ]
                }
            ]
        },
        {
            "label": "Producten",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "items", "label": "Producten"},
                    ]
                }
            ]
        },
        {
            "label": "Totalen",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "net_total", "label": "Subtotaal"},
                        {"fieldname": "btw_0", "label": "BTW 0%"},
                        {"fieldname": "btw_9", "label": "BTW 9%"},
                        {"fieldname": "btw_21", "label": "BTW 21%"},
                        {"fieldname": "total_btw", "label": "Totaal BTW"},
                        {"fieldname": "grand_total", "label": "Totaalbedrag"},
                    ]
                }
            ]
        },
    ]

    create_field_layout("Zenyu Quote", sections)

def setup_zenyu_invoice_layout():
    """Setup field layout for Zenyu Invoice"""
    sections = [
        {
            "label": "Klantinformatie",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "customer", "label": "Klant"},
                        {"fieldname": "contact_person", "label": "Contactpersoon"},
                        {"fieldname": "customer_name", "label": "Klantnaam"},
                    ]
                }
            ]
        },
        {
            "label": "Factuur Details",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "invoice_date", "label": "Factuurdatum"},
                        {"fieldname": "due_date", "label": "Vervaldatum"},
                        {"fieldname": "payment_terms", "label": "Betalingstermijn"},
                        {"fieldname": "status", "label": "Status"},
                        {"fieldname": "payment_status", "label": "Betalingsstatus"},
                    ]
                }
            ]
        },
        {
            "label": "Producten",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "items", "label": "Producten"},
                    ]
                }
            ]
        },
        {
            "label": "Totalen",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "net_total", "label": "Subtotaal"},
                        {"fieldname": "btw_0", "label": "BTW 0%"},
                        {"fieldname": "btw_9", "label": "BTW 9%"},
                        {"fieldname": "btw_21", "label": "BTW 21%"},
                        {"fieldname": "total_btw", "label": "Totaal BTW"},
                        {"fieldname": "grand_total", "label": "Totaalbedrag"},
                        {"fieldname": "paid_amount", "label": "Betaald Bedrag"},
                        {"fieldname": "outstanding_amount", "label": "Openstaand Bedrag"},
                    ]
                }
            ]
        },
        {
            "label": "Betaling",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "payment_link", "label": "Payment Link"},
                        {"fieldname": "payment_url", "label": "Payment URL"},
                        {"fieldname": "payment_method", "label": "Betaalmethode"},
                        {"fieldname": "paid_at", "label": "Betaald Op"},
                    ]
                }
            ]
        },
    ]

    create_field_layout("Zenyu Invoice", sections)

def setup_zenyu_product_layout():
    """Setup field layout for Zenyu Product"""
    sections = [
        {
            "label": "Basisinformatie",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "product_code", "label": "Productcode"},
                        {"fieldname": "product_name", "label": "Productnaam"},
                        {"fieldname": "category", "label": "Categorie"},
                        {"fieldname": "is_active", "label": "Actief"},
                    ]
                }
            ]
        },
        {
            "label": "Details",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "description", "label": "Omschrijving"},
                        {"fieldname": "unit_of_measure", "label": "Eenheid"},
                    ]
                }
            ]
        },
        {
            "label": "Prijzen & BTW",
            "columns": [
                {
                    "fields": [
                        {"fieldname": "standard_rate", "label": "Standaard Prijs"},
                        {"fieldname": "default_btw_rate", "label": "Standaard BTW %"},
                    ]
                }
            ]
        },
    ]

    create_field_layout("Zenyu Product", sections)

def execute():
    """Main execution function"""
    frappe.init(site="zenyu.localhost")
    frappe.connect()
    frappe.set_user("Administrator")

    print("\n🚀 Setting up CRM Fields Layouts for Zenyu DocTypes...\n")

    try:
        setup_zenyu_quote_layout()
        setup_zenyu_invoice_layout()
        setup_zenyu_product_layout()

        frappe.db.commit()
        print("\n✅ All field layouts created successfully!\n")

    except Exception as e:
        frappe.db.rollback()
        print(f"\n❌ Error: {str(e)}\n")
        raise
    finally:
        frappe.destroy()

if __name__ == "__main__":
    execute()
