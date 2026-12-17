# Student Result Management System

A simple menu-driven Student Result Management System developed using Python. This project allows users to add student records, view marks, and check examination results.

## Features

- **Add Student:** Enter student names and their marks.
- **View Students:** Display all registered students and their marks.
- **Check Results:** Check whether a student has passed or failed.
- **Pass/Fail Calculation:** Students scoring 40 or above are considered PASS.
- **Interactive Menu:** Simple command-line interface.

## Technologies Used

- Python 3
- Dictionaries
- Conditional Statements
- Loops
- User Input and Output

## Project Structure

```text
student-result-management-system/
│
├── student_result_manager.py
├── README.md
└── .gitignore
```

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/JayaPrakash61/student-result-management-system.git
```

2. Navigate to the project directory:

```bash
cd student-result-management-system
```

3. Run the Python program:

```bash
python student_result_manager.py
```

## Application Menu

```text
Student Result Management System
1. Add Student
2. View Student
3. Check Result
4. Exit
```

## Result Criteria

| Marks        | Result |
| ------------ | ------ |
| 40 and above | PASS   |
| Below 40     | FAIL   |

## Current Limitations

- Student records are stored temporarily in memory.
- Records are lost when the program exits.
- Each student is identified by their name.

## Future Improvements

- Database integration for permanent storage.
- Input validation for marks.
- Student ID generation.
- Search and update student records.
- Graphical User Interface (GUI).

## Author

**JayaPrakash61**

GitHub: https://github.com/JayaPrakash61
