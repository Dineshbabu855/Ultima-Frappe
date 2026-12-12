import frappe
from frappe.model.document import Document
class Replacement(Document):
    def validate(self):
        if self.defective_item == self.replacement_item and self.defective_serial_no == self.replacement_serial_no:
            frappe.throw("Defective and Replacement Serial cannot be the same")
    def on_submit(self):
        doc = frappe.new_doc("Stock Entry")
        doc.company = self.company
        doc.stock_entry_type = "Material Receipt"
        doc.posting_date = self.posting_date
        doc.set_posting_time = 1
        doc.append("items", {"t_warehouse": self.defective_warehouse,"item_code": self.defective_item,"qty": 1,"use_serial_batch_fields": 1,"serial_no": self.defective_serial_no})
        doc.insert()
        doc.submit()
        self.db_set("return_stock_entry", doc.name)
        doc = frappe.new_doc("Sales Invoice")
        doc.company = self.company
        doc.customer = self.customer
        doc.posting_date = self.posting_date
        doc.due_date = self.posting_date
        doc.set_posting_time = 1
        doc.update_stock = 1
        doc.ignore_pricing_rule = 1
        doc.append("items", {"item_code": self.replacement_item,"warehouse": self.source_warehouse,"qty": 1,"use_serial_batch_fields": 1,"serial_no": self.replacement_serial_no,"is_free_item": 1,"rate": 0,"price_list_rate": 0,"allow_zero_valuation_rate":1})
        doc.rate= 0
        doc.price_list_rate= 0
        doc.insert()
        doc.submit()
        self.db_set("replacement_invoice", doc.name)
        flag = False
        doc = frappe.new_doc("Stock Entry")
        doc.company = self.company
        doc.stock_entry_type = "Material Receipt"
        doc.posting_date = self.posting_date
        doc.set_posting_time = 1
        for r in self.recovered_parts:
            if r.working_condition =="Working":
                flag = True
                doc.append("items", {"t_warehouse": r.target_warehouse,"item_code": r.item_code,"qty": r.qty,"use_serial_batch_fields": 1,"serial_no": r.serial_no})
        if flag:
            doc.insert()
            doc.submit()
            self.db_set("recovery_stock_entry",doc.name)
            doc = frappe.new_doc("Stock Entry")
            doc.company = self.company
            doc.stock_entry_type = "Material Issue"
            doc.posting_date = self.posting_date
            doc.set_posting_time = 1
            doc.append("items", {"s_warehouse": self.defective_warehouse,"item_code": self.defective_item,"qty": 1,"use_serial_batch_fields": 1,"serial_no": self.defective_serial_no})
            doc.insert()
            doc.submit()
            self.db_set("dismantling_entry",doc.name)
        doc = frappe.get_doc("Warranty Claim",self.warranty_claim)
        doc.status = "Closed"
        doc.save()
        frappe.db.commit()