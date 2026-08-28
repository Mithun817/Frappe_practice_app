import frappe

@frappe.whitelist()
def custom_method():
    records = frappe.get_list(
        "ToDo",
        fields = ["name" , "description" , "owner"],
        order_by = "creation desc",
        limit_page_length = 5
    )

    for record in records:
        record["email"] = frappe.db.get_value(
            "User",
            record["owner"],
            "email"
        )

    timestamp = frappe.utils.now()

    return {
        "Timestamp" : timestamp,
        "Records" : records
    }
    