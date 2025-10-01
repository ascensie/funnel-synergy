# Copyright (c) 2025, Zenyu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class KvKOrganization(Document):
	def validate(self):
		# Validate KvK number format (8 digits)
		if self.kvk_number and len(self.kvk_number) != 8:
			frappe.throw("KvK number must be exactly 8 digits")

		if self.kvk_number and not self.kvk_number.isdigit():
			frappe.throw("KvK number must contain only digits")
