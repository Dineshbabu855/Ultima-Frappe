
frappe.ui.form.on("Maintenance Visit", {
        setup(frm) {
        frm.set_query("item_code", "custom_material_used", () => {
            return { filters: {is_stock_item: 1,disabled: 0}};
        });
        frm.set_query("source_warehouse", "custom_material_used", () => {
            return {filters: {company: frm.doc.company,is_group: 0,disabled: 0}};
        });
        frm.set_query("custom_warranty_expense_account", () => {
            return {filters: {company: frm.doc.company,root_type: "Expense",is_group: 0,disabled: 0}};
        });
        frm.set_query("custom_quality_inspection", () => {
            return {filters: {item_code: frm.doc.purposes[0].item_code, docstatus: 1,status: "Accepted"}};
        });
    }
})