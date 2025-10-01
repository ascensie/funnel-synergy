# Copyright (c) 2025, Zenyu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import add_days, now_datetime
import qrcode
import io
import base64

class PaymentLink(Document):
	def before_insert(self):
		# Set expiration date (14 days from now)
		if not self.expires_at:
			self.expires_at = add_days(now_datetime(), 14)

	def after_insert(self):
		# Generate QR code for payment URL
		if self.payment_url:
			self.generate_qr_code()

	def generate_qr_code(self):
		"""Generate QR code for payment URL"""
		qr = qrcode.QRCode(
			version=1,
			error_correction=qrcode.constants.ERROR_CORRECT_L,
			box_size=10,
			border=4,
		)
		qr.add_data(self.payment_url)
		qr.make(fit=True)

		img = qr.make_image(fill_color="black", back_color="white")

		# Convert to base64
		buffered = io.BytesIO()
		img.save(buffered, format="PNG")
		img_str = base64.b64encode(buffered.getvalue()).decode()

		# Save as data URI
		self.qr_code = f"data:image/png;base64,{img_str}"
		self.save(ignore_permissions=True)
