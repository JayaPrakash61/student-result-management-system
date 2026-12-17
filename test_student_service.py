
from services.student_service import (
    add_student,
    get_all_students,
    get_student_by_id,
    search_students,
    update_student,
    delete_student
)


# 1. Add student
student_id = add_student(
    "Rahul Kumar",
    "rahul@example.com",
    "9876543210"
)

print("\nStudent added successfully!")
print("Student ID:", student_id)


# 2. View all students
print("\nAll Students:")
for student in get_all_students():
    print(student)


# 3. Search student
print("\nSearch Results:")
print(search_students("Rahul"))


# 4. Update student
updated = update_student(
    student_id,
    "Rahul Sharma",
    "rahul@example.com",
    "9876543210"
)

print("\nStudent Updated:", updated)


# 5. Get student by ID
print("\nStudent Details:")
print(get_student_by_id(student_id))


# 6. Delete student
deleted = delete_student(student_id)

print("\nStudent Deleted:", deleted)
