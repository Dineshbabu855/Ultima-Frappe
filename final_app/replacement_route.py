import frappe
from frappe.model.mapper import get_mapped_doc
@frappe.whitelist()
def make_replacement(source_name, target_doc=None):
    return get_mapped_doc("Warranty Claim",source_name,{
            "Warranty Claim": {
                "doctype": "Replacement",
                "field_map": {
                    "name": "warranty_claim",
                    "item_code": "defective_item",
                    "serial_no": "defective_serial_no"
                }
            }
        },
        target_doc
    )