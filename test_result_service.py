from services.student_service import add_student
from services.subject_service import add_subject
from services.result_service import add_marks, get_student_result

# Use unique details for each test run
student_id = add_student(
    "Arjun Kumar",
    "arjun3@example.com",
    "9876543210"
)

math_id = add_subject("Mathematics 3", 100)
python_id = add_subject("Python 3", 100)
database_id = add_subject("Database 3", 100)

add_marks(student_id, math_id, 85)
add_marks(student_id, python_id, 92)
add_marks(student_id, database_id, 78)

result = get_student_result(student_id)

print("\n--- STUDENT RESULT ---")
print("Student:", result["student_name"])
print("Total:", result["total_obtained"], "/", result["total_maximum"])
print("Percentage:", result["percentage"], "%")
print("Grade:", result["grade"])
print("Result:", result["result"])