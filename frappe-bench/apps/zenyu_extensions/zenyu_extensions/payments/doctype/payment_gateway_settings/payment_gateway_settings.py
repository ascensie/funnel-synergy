# Copyright (c) 2025, Zenyu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class PaymentGatewaySettings(Document):
	def before_save(self):
		# Auto-generate webhook URL
		if not self.webhook_url:
			site_url = frappe.utils.get_url()
			self.webhook_url = f"{site_url}/api/method/zenyu_extensions.payments.webhook_handler.process_webhook"

	def validate(self):
		# Validate only one active gateway per organization
		if self.is_active:
			existing = frappe.get_all(
				"Payment Gateway Settings",
				filters={
					"organization": self.organization,
					"is_active": 1,
					"name": ["!=", self.name]
				}
			)
			if existing:
				frappe.throw("Er is al een actieve payment gateway voor deze organisatie. Deactiveer eerst de andere gateway.")
