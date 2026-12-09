from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class N8NWorkflow(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="N8N-", digits=5)
	pass
