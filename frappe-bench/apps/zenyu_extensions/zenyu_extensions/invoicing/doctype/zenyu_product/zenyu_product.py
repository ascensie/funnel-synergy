# Copyright (c) 2025, Zenyu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class ZenyuProduct(Document):
	def validate(self):
		"""Validate product data"""
		# Ensure product code is uppercase
		if self.product_code:
			self.product_code = self.product_code.upper()

		# Ensure standard rate is positive
		if self.standard_rate and self.standard_rate < 0:
			frappe.throw("Standaard prijs moet positief zijn")

	def before_save(self):
		"""Hook before saving"""
		pass

	def on_update(self):
		"""Hook after update"""
		pass
