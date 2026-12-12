import frappe
from frappe.utils import flt 
def make_material_issue(doc, method=None):
    if not doc.custom_is_material_consumbed:
        return
    doc1 = frappe.new_doc("Stock Entry")
    doc1.company = doc.company
    doc1.stock_entry_type = "Material Issue"
    doc1.posting_date = doc.mntc_date
    doc1.set_posting_time = 1
    for r in doc. custom_material_used:
        if flt(r.quantity) <= 0:
            frappe.throw("Quantity must be greater than zero")
        doc1.append("items", {"item_code": r.item_code,"s_warehouse": r.source_warehouse,"qty": r.quantity,"use_serial_batch_fields": 1,"serial_no": r.serial_no,"expense_account": doc.custom_warranty_expense_account})
    doc1.insert()
    doc1.submit()
    doc.db_set("custom_stock_entry", doc1.name)
    total_cost = 0
    i = 0
    for r in doc. custom_material_used:
        item = doc1.items[i]
        r.db_set("amount", item.basic_rate)
        total_cost += flt(item.basic_amount)
        i += 1