# Copyright (c) 2026, Mithun R and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Restaurant(Document):
	def validate(self):
		frappe.utils.logger.set_log_level("DEBUG")
		logger = frappe.logger("restaurant_log")
		if self.ratings == 0:
			logger.error("Restaurant ratings should not be zero")
		else:
			logger.info("Restaurant record added")

