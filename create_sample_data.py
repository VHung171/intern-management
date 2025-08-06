import frappe

def create_sample_data():
    # Tạo công ty
    if not frappe.db.exists("Company", {"company_name": "ABC Technology"}):
        company = frappe.new_doc("Company")
        company.company_name = "ABC Technology"
        company.insert()
    else:
        company = frappe.get_doc("Company", {"company_name": "ABC Technology"})

    # Tạo phòng ban
    if not frappe.db.exists("Department", {"department_name": "HR Department"}):
        department = frappe.new_doc("Department")
        department.department_name = "HR Department"
        department.company = company.name
        department.insert()

    # Tạo thực tập sinh
    if not frappe.db.exists("Intern", {"email": "vana@example.com"}):
        intern = frappe.new_doc("Intern")
        intern.full_name = "Nguyễn Văn A"
        intern.email = "vana@example.com"
        intern.gender = "Male"
        intern.company = company.name

        # Kiểm tra xem trường internship_log có tồn tại
        if "Internship_log" in [f.fieldname for f in intern.meta.fields]:
            intern.append("Internship_log", {
                "date": "06-08-2025",
                "description": "",
                "supervisor_comment": ""
            })

        intern.insert()

    else:
        intern = frappe.get_doc("Intern", {"email": "vana@example.com"})

    # Tạo đánh giá
    # if not frappe.db.exists("Evaluation", {"intern": intern.name}):
    #     evaluation = frappe.new_doc("Evaluation")
    #     evaluation.intern = intern.name
    #     evaluation.score = 8.5
    #     evaluation.evaluation_type = "Cuối kỳ"
    #     evaluation.feedback = "Có tiến bộ tốt"

    