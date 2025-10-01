# Copyright (c) 2025, Zenyu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt, add_days, now_datetime, getdate

class ZenyuInvoice(Document):
	def validate(self):
		"""Validate and calculate totals"""
		self.calculate_totals()
		self.set_due_date()
		self.update_status()
		self.calculate_outstanding()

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

	def set_due_date(self):
		"""Set due date based on payment terms"""
		if not self.due_date and self.invoice_date and self.payment_terms:
			if self.payment_terms == "Direct":
				self.due_date = self.invoice_date
			else:
				days = int(self.payment_terms)
				self.due_date = add_days(self.invoice_date, days)

	def calculate_outstanding(self):
		"""Calculate outstanding amount"""
		self.outstanding_amount = flt(self.grand_total) - flt(self.paid_amount)

	def update_status(self):
		"""Update status based on payment and dates"""
		# Update payment status
		if flt(self.paid_amount) >= flt(self.grand_total):
			self.payment_status = "Betaald"
			self.status = "Betaald"
			if not self.paid_at:
				self.paid_at = now_datetime()
		elif flt(self.paid_amount) > 0:
			self.payment_status = "Gedeeltelijk"
		else:
			self.payment_status = "In afwachting"

		# Check if overdue
		if self.status != "Betaald" and self.due_date:
			if getdate(self.due_date) < getdate():
				self.status = "Achterstallig"
			elif self.status == "Concept":
				pass  # Keep as draft
			else:
				self.status = "Openstaand"

	@frappe.whitelist()
	def generate_payment_link(self):
		"""Generate payment link using existing Stripe integration"""
		if self.payment_link:
			frappe.throw("Payment link bestaat al voor deze factuur")

		if self.payment_status == "Betaald":
			frappe.throw("Deze factuur is al betaald")

		# Use existing stripe integration
		from zenyu_extensions.payments.stripe_integration import create_payment_link_for_invoice

		try:
			payment_link_doc = create_payment_link_for_invoice(self.name)

			# Link payment link to invoice
			self.payment_link = payment_link_doc.name
			self.save()

			return {
				"success": True,
				"payment_link_id": payment_link_doc.name,
				"payment_url": payment_link_doc.payment_url,
				"qr_code": payment_link_doc.qr_code,
			}
		except Exception as e:
			frappe.log_error(frappe.get_traceback(), "Generate Payment Link Failed")
			frappe.throw(f"Fout bij genereren betaallink: {str(e)}")

	@frappe.whitelist()
	def mark_as_paid(self, paid_amount=None, payment_date=None):
		"""Mark invoice as paid"""
		self.paid_amount = paid_amount or self.grand_total
		self.paid_at = payment_date or now_datetime()
		self.payment_status = "Betaald"
		self.status = "Betaald"
		self.outstanding_amount = 0
		self.save()
		return self

	@frappe.whitelist()
	def send_invoice_email(self):
		"""Send invoice via email"""
		# TODO: Implement email sending with PDF attachment
		from zenyu_extensions.invoicing.email_sender import send_invoice_email
		return send_invoice_email(self.name)

	def on_update(self):
		"""Hook after update"""
		# Update linked payment link status if needed
		if self.payment_link and self.payment_status == "Betaald":
			payment_link = frappe.get_doc("Payment Link", self.payment_link)
			if payment_link.status != "Paid":
				payment_link.status = "Paid"
				payment_link.paid_at = self.paid_at or now_datetime()
				payment_link.save(ignore_permissions=True)
