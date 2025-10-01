# Copyright (c) 2025, Zenyu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt, add_days, now_datetime

class ZenyuQuote(Document):
	def validate(self):
		"""Validate and calculate totals"""
		self.calculate_totals()
		self.set_valid_until()
		self.update_status()

	def calculate_totals(self):
		"""Calculate line items and totals"""
		net_total = 0
		btw_breakdown = {0: 0, 9: 0, 21: 0}

		for item in self.items:
			# Calculate line item amounts
			item.amount = flt(item.quantity) * flt(item.unit_price)
			btw_rate = flt(item.btw_rate)
			item.btw_amount = item.amount * (btw_rate / 100)
			item.total_amount = item.amount + item.btw_amount

			# Accumulate totals
			net_total += item.amount
			if btw_rate in btw_breakdown:
				btw_breakdown[btw_rate] += item.btw_amount

		# Set document totals
		self.net_total = net_total
		self.btw_0 = btw_breakdown[0]
		self.btw_9 = btw_breakdown[9]
		self.btw_21 = btw_breakdown[21]
		self.total_btw = sum(btw_breakdown.values())
		self.grand_total = self.net_total + self.total_btw

	def set_valid_until(self):
		"""Set default valid_until date (30 days from quote date)"""
		if not self.valid_until and self.quote_date:
			self.valid_until = add_days(self.quote_date, 30)

	def update_status(self):
		"""Update status based on valid_until date"""
		if self.status not in ["Geaccepteerd", "Afgewezen"]:
			if self.valid_until and self.valid_until < now_datetime().date():
				self.status = "Verlopen"

	@frappe.whitelist()
	def mark_as_sent(self):
		"""Mark quote as sent"""
		self.status = "Verstuurd"
		self.save()
		return self

	@frappe.whitelist()
	def mark_as_accepted(self):
		"""Mark quote as accepted"""
		self.status = "Geaccepteerd"
		self.save()
		return self

	@frappe.whitelist()
	def mark_as_rejected(self):
		"""Mark quote as rejected"""
		self.status = "Afgewezen"
		self.save()
		return self

	@frappe.whitelist()
	def convert_to_invoice(self):
		"""Convert quote to invoice"""
		# Create invoice from quote
		invoice = frappe.new_doc("Zenyu Invoice")
		invoice.customer = self.customer
		invoice.contact_person = self.contact_person
		invoice.customer_name = self.customer_name
		invoice.quote_reference = self.name
		invoice.invoice_date = now_datetime().date()

		# Copy items
		for item in self.items:
			invoice.append("items", {
				"product": item.product,
				"product_name": item.product_name,
				"description": item.description,
				"quantity": item.quantity,
				"unit_of_measure": item.unit_of_measure,
				"unit_price": item.unit_price,
				"btw_rate": item.btw_rate,
			})

		# Copy notes
		invoice.notes = self.notes
		invoice.terms_and_conditions = self.terms_and_conditions

		invoice.insert(ignore_permissions=True)

		# Update quote status
		self.status = "Geaccepteerd"
		self.save()

		return invoice.name
