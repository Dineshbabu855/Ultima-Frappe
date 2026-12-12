frappe.ui.form.on("Warranty Claim", {
	refresh(frm){
        frm.remove_custom_button("Maintenance Visit")
        if (!frm.doc.__islocal && ["Open", "Work In Progress"].includes(frm.doc.status) && frm.doc.custom_is_reparable) {
			frm.add_custom_button(__("Maintenance Visit"), () => {
				frappe.model.open_mapped_doc({
					method: "erpnext.support.doctype.warranty_claim.warranty_claim.make_maintenance_visit",
					frm: frm,
				});
			});
		}
        else if (!frm.doc.__islocal && ["Open", "Work In Progress"].includes(frm.doc.status)&& ! frm.doc.custom_is_reparable) {
			frm.add_custom_button(__("Replacement"), () => {
				frappe.model.open_mapped_doc({
					method: "final_app.replacement_route.make_replacement",
					frm: frm,
				});
			});
		}
    }
})