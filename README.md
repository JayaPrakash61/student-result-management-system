# Student Result Management System

A Python-based desktop application for managing students, subjects, academic marks, results, and performance analytics.

## Features

- Student Management: Add, view, search, update, and delete student records.
- Subject Management: Create and manage subjects with configurable maximum marks.
- Results Management: Enter and update subject-wise marks.
- Automatic Result Calculation: Calculate totals, percentages, grades, and pass/fail status.
- Dashboard Analytics: View student statistics and performance charts.
- PDF Report Cards: Generate individual student report cards.
- SQLite Database: Store records persistently.
- Input Validation: Handle invalid entries and duplicate records.

## Technologies Used

- Python
- CustomTkinter
- SQLite
- Matplotlib
- ReportLab
- unittest
- Git and GitHub

## Project Structure

```text
student-result-management-system/
├── database/
├── gui/
├── reports/
├── services/
├── tests/
├── student_result_manager.py
├── test_database.py
├── test_pdf_generator.py
├── test_result_service.py
├── test_student_service.py
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/JayaPrakash61/student-result-management-system.git
```

2. Navigate into the project:

```bash
cd student-result-management-system
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install customtkinter matplotlib reportlab
```

## Run the Application

Initialize the database:

```bash
python database/db_manager.py
```

Launch the desktop application:

```bash
python -m gui.dashboard
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Database

The application uses SQLite to store student records, subjects, and marks.

The database file is created locally and is excluded from Git tracking.

## Testing

The current automated test suite contains 7 tests, all passing.

## Future Improvements

- User authentication and role-based access.
- Export reports for multiple students.
- Improved dashboard visualizations.
- Database backup and restore.
- Application packaging for Windows.

## Author

Developed as a Python desktop application project.
