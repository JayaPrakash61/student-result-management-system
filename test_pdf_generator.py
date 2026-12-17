from reports.pdf_generator import generate_student_report
from services.student_service import get_all_students

students = get_all_students()

if not students:
    print("Please add a student first.")
else:
    student_id = students[0]["student_id"]

    try:
        pdf_path = generate_student_report(student_id)
        print("PDF generated successfully!")
        print("Location:", pdf_path)

    except ValueError as error:
        print("Cannot generate report:", error)