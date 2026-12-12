frappe.ui.form.on("Replacement", {
    setup(frm) {
        frm.set_query("customer", () => {
            return { filters: {disabled: 0}}
        })
        frm.set_query("defective_item", () => {
            return { filters: {has_serial_no: 1,is_stock_item: 1}}
        })
        frm.set_query("defective_serial_no", () => {
            return { filters: {company: frm.doc.company  ,customer: frm.doc.customer  ,item_code: frm.doc.defective_item  ,status: "Delivered",warranty_expiry_date: [">=", frappe.datetime.get_today()]}}
        })
        frm.set_query("defective_warehouse", () => {
            return { filters: {company: frm.doc.company  ,is_group: 0,disabled: 0}}
        })
        frm.set_query("replacement_item", () => {
            return { filters: {has_serial_no: 1,is_stock_item: 1,is_sales_item: 1,disabled: 0}}
        })
        frm.set_query("source_warehouse",()=>{
            return { filters:{company : frm.doc.company  ,is_group: 0,disabled: 0}}
        })
        frm.set_query("replacement_serial_no", () => {
           return { filters: {item_code: frm.doc.replacement_item  ,warehouse: frm.doc.source_warehouse||"",status: "Active",}}
        })
        frm.set_query("bom",()=>{
            return { filters:{item:frm.doc.replacement_item  ,is_active: 1,docstatus: 1}}
        })
    },
    async bom(frm) {
    if(!frm.doc.bom){
        return
    }
    const bom =await frappe.db.get_doc("BOM", frm.doc.bom);
    frm.clear_table("recovered_parts");
    bom.items.forEach(item => {
        frm.add_child("recovered_parts", {
            item_code: item.item_code,
            qty: bom.quantity,
            condition: "Not Inspected"
        });
    });
    frm.refresh_field("recovered_parts");
    }
});