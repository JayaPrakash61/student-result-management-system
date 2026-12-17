from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from database.db_manager import get_connection
from gui.theme import COLORS, FONTS, RADIUS, apply_theme

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import sqlite3
from tkinter import ttk
from reports.pdf_generator import generate_student_report
import os

from services.student_service import (
    add_student,
    get_all_students,
    search_students,
    update_student,
    delete_student
)

from services.subject_service import (
    add_subject,
    get_all_subjects,
    delete_subject
)

from services.result_service import (
    add_marks,
    update_marks,
    get_student_result
)


# Appearance settings
ctk.set_appearance_mode("light")
apply_theme()

from gui.theme import COLORS, FONTS, RADIUS


class StudentManagementApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Student Result Management System")
        self.geometry("1150x750")
        self.minsize(950, 650)
        self.configure(fg_color=COLORS["background"])

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.show_dashboard()

    # ---------------- SIDEBAR ----------------

    def create_sidebar(self):

        
# Floating warm glass-style sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=24,
            fg_color=COLORS["sidebar"],
            border_width=1,
            border_color=COLORS["border"]
            )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(18, 10),
            pady=18
            )
        

        self.sidebar.grid_propagate(False)


        self.sidebar.grid_rowconfigure(6, weight=1)

        title = ctk.CTkLabel(
            self.sidebar,
            text="STUDENT\nMANAGER",
            font=("Arial", 22, "bold")
        )
        title.grid(row=0, column=0, padx=20, pady=30)

        self.create_nav_button("Dashboard", 1)
        self.create_nav_button("Students", 2)
        self.create_nav_button("Subjects", 3)
        self.create_nav_button("Results", 4)
        self.create_nav_button("Analytics", 5)

        footer = ctk.CTkLabel(
            self.sidebar,
            text="Version 1.0",
            text_color="gray"
        )
        footer.grid(row=7, column=0, pady=20)

    def create_nav_button(self, text, row):

        button = ctk.CTkButton(
            self.sidebar,
            text=text,
            height=40,
            corner_radius=8,
            anchor="w",
            command=lambda: self.show_page(text)
        )

        button.grid(
            row=row,
            column=0,
            padx=15,
            pady=8,
            sticky="ew"
        )

    # ---------------- PAGE NAVIGATION ----------------

    def clear_main_frame(self):

        if hasattr(self, "main_frame"):
            self.main_frame.destroy()

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="transparent"
        )

        self.main_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=25,
            pady=25
        )

        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(1, weight=1)

    def show_page(self, page_name):

        if page_name == "Dashboard":
            self.show_dashboard()

        elif page_name == "Students":
            self.show_students()

        elif page_name == "Subjects":
            self.show_subjects()

        elif page_name == "Results":
            self.show_results()

        elif page_name == "Analytics":
            self.show_analytics()

        else:
            messagebox.showinfo(
            "Coming Soon",
            f"{page_name} page will be developed next."
        )

    # ---------------- DASHBOARD ----------------

    def show_dashboard(self):

        self.clear_main_frame()

        heading = ctk.CTkLabel(
            self.main_frame,
            text="Dashboard",
            font=("Arial", 30, "bold")
        )

        heading.grid(
            row=0,
            column=0,
            sticky="w",
            pady=(10, 25)
        )

        students = get_all_students()
        subjects = get_all_subjects()

        cards_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        cards_frame.grid(row=1, column=0, sticky="new")
        cards_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.create_stat_card(
            cards_frame, "Total Students", len(students), 0
        )

        self.create_stat_card(
            cards_frame, "Total Subjects", len(subjects), 1
        )

        self.create_stat_card(
            cards_frame, "Results Generated", 0, 2
        )

        welcome = ctk.CTkLabel(
            self.main_frame,
            text="Welcome to Student Result Management System!",
            font=("Arial", 20)
        )

        welcome.grid(
            row=2,
            column=0,
            pady=60
        )

    def create_stat_card(self, parent, title, value, column):

        card = ctk.CTkFrame(
            parent,
            corner_radius=15,
            height=130
        )

        card.grid(
            row=0,
            column=column,
            padx=10,
            pady=10,
            sticky="ew"
        )

        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 15)
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 28, "bold")
        ).pack()

    # ---------------- STUDENTS PAGE ----------------

    def show_students(self):

        self.clear_main_frame()

        heading = ctk.CTkLabel(
            self.main_frame,
            text="Student Management",
            font=("Arial", 30, "bold")
        )

        heading.grid(
            row=0,
            column=0,
            sticky="w",
            pady=(5, 20)
        )

        # Search and Add Student section
        toolbar = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        toolbar.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 15)
        )

        toolbar.grid_columnconfigure(0, weight=1)

        self.search_entry = ctk.CTkEntry(
            toolbar,
            placeholder_text="Search by student name or email...",
            height=40
        )

        self.search_entry.grid(
            row=0,
            column=0,
            padx=(0, 10),
            sticky="ew"
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.load_students(
                self.search_entry.get()
            )
        )

        add_button = ctk.CTkButton(
            toolbar,
            text="+ Add Student",
            height=40,
            command=self.open_add_student
        )

        add_button.grid(row=0, column=1)

        # Student table container
        self.table_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            corner_radius=10
        )

        self.table_frame.grid(
            row=2,
            column=0,
            sticky="nsew"
        )

        self.table_frame.grid_columnconfigure(0, weight=1)

        self.load_students()

    # ---------------- LOAD STUDENTS ----------------

    def load_students(self, keyword=""):

        for widget in self.table_frame.winfo_children():
            widget.destroy()

        if keyword.strip():
            students = search_students(keyword)
        else:
            students = get_all_students()

        # Table headings
        headers = [
            "ID", "Name", "Email", "Phone", "Actions"
        ]

        for column, header in enumerate(headers):

            label = ctk.CTkLabel(
                self.table_frame,
                text=header,
                font=("Arial", 13, "bold")
            )

            label.grid(
                row=0,
                column=column,
                padx=8,
                pady=12,
                sticky="w"
            )

        # Student records
        for row_index, student in enumerate(students, start=1):

            values = [
                student["student_id"],
                student["name"],
                student["email"] or "-",
                student["phone"] or "-"
            ]

            for column, value in enumerate(values):

                label = ctk.CTkLabel(
                    self.table_frame,
                    text=str(value),
                    font=("Arial", 12)
                )

                label.grid(
                    row=row_index,
                    column=column,
                    padx=8,
                    pady=10,
                    sticky="w"
                )

            actions = ctk.CTkFrame(
                self.table_frame,
                fg_color="transparent"
            )

            actions.grid(
                row=row_index,
                column=4,
                padx=5,
                pady=5
            )

            edit_button = ctk.CTkButton(
                actions,
                text="Edit",
                width=55,
                height=28,
                command=lambda s=student: self.open_edit_student(s)
            )

            edit_button.pack(side="left", padx=3)

            delete_button = ctk.CTkButton(
                actions,
                text="Delete",
                width=65,
                height=28,
                fg_color="#B83232",
                hover_color="#8B2020",
                command=lambda sid=student["student_id"]:
                    self.confirm_delete_student(sid)
            )

            delete_button.pack(side="left", padx=3)

        if not students:

            ctk.CTkLabel(
                self.table_frame,
                text="No students found.",
                font=("Arial", 15)
            ).grid(
                row=1,
                column=0,
                columnspan=5,
                pady=30
            )

    # ---------------- ADD STUDENT ----------------

    def open_add_student(self):

        self.student_form(
            title="Add New Student"
        )

    # ---------------- EDIT STUDENT ----------------

    def open_edit_student(self, student):

        self.student_form(
            title="Update Student",
            student=student
        )

    # ---------------- STUDENT FORM ----------------

    def student_form(self, title, student=None):

        window = ctk.CTkToplevel(self)

        window.title(title)
        window.geometry("420x430")
        window.resizable(False, False)
        window.transient(self)
        window.grab_set()

        ctk.CTkLabel(
            window,
            text=title,
            font=("Arial", 23, "bold")
        ).pack(pady=25)

        ctk.CTkLabel(
            window,
            text="Student Name"
        ).pack(anchor="w", padx=40)

        name_entry = ctk.CTkEntry(
            window,
            width=330,
            height=38,
            placeholder_text="Enter student name"
        )
        name_entry.pack(pady=(5, 15))

        ctk.CTkLabel(
            window,
            text="Email Address"
        ).pack(anchor="w", padx=40)

        email_entry = ctk.CTkEntry(
            window,
            width=330,
            height=38,
            placeholder_text="Enter email address"
        )
        email_entry.pack(pady=(5, 15))

        ctk.CTkLabel(
            window,
            text="Phone Number"
        ).pack(anchor="w", padx=40)

        phone_entry = ctk.CTkEntry(
            window,
            width=330,
            height=38,
            placeholder_text="Enter phone number"
        )
        phone_entry.pack(pady=(5, 20))

        if student:

            name_entry.insert(0, student["name"])
            email_entry.insert(0, student["email"] or "")
            phone_entry.insert(0, student["phone"] or "")

        def save_student():

            name = name_entry.get()
            email = email_entry.get()
            phone = phone_entry.get()

            try:

                if student:

                    update_student(
                        student["student_id"],
                        name,
                        email,
                        phone
                    )

                    messagebox.showinfo(
                        "Success",
                        "Student updated successfully!"
                    )

                else:

                    add_student(
                        name,
                        email,
                        phone
                    )

                    messagebox.showinfo(
                        "Success",
                        "Student added successfully!"
                    )

                window.destroy()
                self.load_students()
                self.refresh_dashboard_if_needed()

            except ValueError as error:

                messagebox.showerror(
                    "Validation Error",
                    str(error)
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    "Database Error",
                    "This email address is already registered."
                )

            except sqlite3.Error as error:

                messagebox.showerror(
                    "Database Error",
                    str(error)
                )

        save_button = ctk.CTkButton(
            window,
            text="Save Student",
            width=200,
            height=40,
            command=save_student
        )

        save_button.pack(pady=10)

    # ---------------- DELETE STUDENT ----------------

    def confirm_delete_student(self, student_id):

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this student?"
        )

        if confirm:

            try:

                deleted = delete_student(student_id)

                if deleted:

                    messagebox.showinfo(
                        "Success",
                        "Student deleted successfully!"
                    )

                else:

                    messagebox.showwarning(
                        "Not Found",
                        "Student record was not found."
                    )

                self.load_students()

            except sqlite3.Error as error:

                messagebox.showerror(
                    "Database Error",
                    str(error)
                )

    # ---------------- REFRESH DASHBOARD ----------------

    def refresh_dashboard_if_needed(self):

        # Dashboard refreshes automatically when reopened
        pass


    # ---------------- SUBJECTS PAGE ----------------

    def show_subjects(self):

        self.clear_main_frame()

        heading = ctk.CTkLabel(
            self.main_frame,
            text="Subject Management",
            font=("Arial", 30, "bold")
        )
        heading.grid(row=0, column=0, sticky="w", pady=(5, 20))

        toolbar = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        toolbar.grid(row=1, column=0, sticky="ew", pady=10)

        add_button = ctk.CTkButton(
            toolbar,
            text="+ Add Subject",
            height=40,
            command=self.open_add_subject
        )
        add_button.pack(side="right")

        self.subject_table = ctk.CTkScrollableFrame(
            self.main_frame
        )
        self.subject_table.grid(
            row=2,
            column=0,
            sticky="nsew"
        )

        self.load_subjects()

    def load_subjects(self):

        for widget in self.subject_table.winfo_children():
            widget.destroy()

        headers = ["ID", "Subject Name", "Maximum Marks", "Action"]

        for col, header in enumerate(headers):
            ctk.CTkLabel(
                self.subject_table,
                text=header,
                font=("Arial", 13, "bold")
            ).grid(row=0, column=col, padx=15, pady=12)

        subjects = get_all_subjects()

        for row, subject in enumerate(subjects, start=1):

            values = [
                subject["subject_id"],
                subject["subject_name"],
                subject["max_marks"]
            ]

            for col, value in enumerate(values):
                ctk.CTkLabel(
                    self.subject_table,
                    text=str(value)
                ).grid(row=row, column=col, padx=15, pady=10)

            delete_button = ctk.CTkButton(
                self.subject_table,
                text="Delete",
                width=75,
                fg_color="#B83232",
                hover_color="#8B2020",
                command=lambda sid=subject["subject_id"]:
                    self.confirm_delete_subject(sid)
            )
            delete_button.grid(row=row, column=3, padx=10, pady=5)

        if not subjects:
            ctk.CTkLabel(
                self.subject_table,
                text="No subjects found."
            ).grid(row=1, column=0, columnspan=4, pady=30)

    def open_add_subject(self):

        window = ctk.CTkToplevel(self)
        window.title("Add Subject")
        window.geometry("400x330")
        window.resizable(False, False)
        window.transient(self)
        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Add New Subject",
            font=("Arial", 23, "bold")
        ).pack(pady=25)

        ctk.CTkLabel(window, text="Subject Name").pack()

        name_entry = ctk.CTkEntry(
            window,
            width=300,
            placeholder_text="Enter subject name"
        )
        name_entry.pack(pady=10)

        ctk.CTkLabel(window, text="Maximum Marks").pack()

        marks_entry = ctk.CTkEntry(
            window,
            width=300,
            placeholder_text="Example: 100"
        )
        marks_entry.insert(0, "100")
        marks_entry.pack(pady=10)

        def save_subject():

            name = name_entry.get()
            marks = marks_entry.get()

            try:
                max_marks = int(marks)

                subject_id = add_subject(name, max_marks)

                if subject_id:
                    messagebox.showinfo(
                        "Success",
                        "Subject added successfully!"
                    )

                    window.destroy()
                    self.load_subjects()

            except ValueError as error:
                messagebox.showerror(
                    "Validation Error",
                    str(error)
                )

            except sqlite3.IntegrityError:
                messagebox.showerror(
                    "Duplicate Subject",
                    "This subject already exists."
                )

            except sqlite3.Error as error:
                messagebox.showerror(
                    "Database Error",
                    str(error)
                )

        ctk.CTkButton(
            window,
            text="Save Subject",
            width=180,
            height=40,
            command=save_subject
        ).pack(pady=15)

    def confirm_delete_subject(self, subject_id):

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Deleting this subject will also delete its marks "
            "for all students. Continue?"
        )

        if confirm:
            try:
                deleted = delete_subject(subject_id)

                if deleted:
                    messagebox.showinfo(
                        "Success",
                        "Subject deleted successfully!"
                    )

                self.load_subjects()

            except sqlite3.Error as error:
                messagebox.showerror(
                    "Database Error",
                    str(error)
                )


    # ---------------- RESULTS PAGE ----------------

    def show_results(self):

        self.clear_main_frame()

        self.main_frame.grid_rowconfigure(1, weight=1)

        heading = ctk.CTkLabel(
            self.main_frame,
            text="Results Management",
            font=("Arial", 30, "bold")
        )
        heading.grid(row=0, column=0, sticky="w", pady=(5, 20))

        students = get_all_students()
        subjects = get_all_subjects()

        if not students or not subjects:
            ctk.CTkLabel(
                self.main_frame,
                text="Please add students and subjects first.",
                font=("Arial", 17)
            ).grid(row=1, column=0, pady=40)
            return

        # Student selection
        ctk.CTkLabel(
            self.main_frame,
            text="Select Student",
            font=("Arial", 14, "bold")
        ).grid(row=1, column=0, sticky="w", pady=(5, 0))

        self.student_options = {
            f'{s["student_id"]} - {s["name"]}': s["student_id"]
            for s in students
        }

        self.student_dropdown = ctk.CTkOptionMenu(
            self.main_frame,
            values=list(self.student_options.keys()),
            command=self.load_student_marks
        )
        self.student_dropdown.grid(
            row=2, column=0, sticky="ew", pady=10
        )

        # Subject selection
        ctk.CTkLabel(
            self.main_frame,
            text="Select Subject",
            font=("Arial", 14, "bold")
        ).grid(row=3, column=0, sticky="w")

        self.subject_options = {
            f'{s["subject_name"]} (Max: {s["max_marks"]})': s
            for s in subjects
        }

        self.subject_dropdown = ctk.CTkOptionMenu(
            self.main_frame,
            values=list(self.subject_options.keys())
        )
        self.subject_dropdown.grid(
            row=4, column=0, sticky="ew", pady=10
        )

        # Marks entry
        ctk.CTkLabel(
            self.main_frame,
            text="Marks Obtained",
            font=("Arial", 14, "bold")
        ).grid(row=5, column=0, sticky="w")

        self.marks_entry = ctk.CTkEntry(
            self.main_frame,
            placeholder_text="Enter marks obtained"
        )
        self.marks_entry.grid(
            row=6, column=0, sticky="ew", pady=10
        )

        # Save marks
        ctk.CTkButton(
            self.main_frame,
            text="Save Marks",
            height=40,
            command=self.save_student_marks
        ).grid(row=7, column=0, sticky="ew", pady=10)

        ctk.CTkButton(
            self.main_frame,
            text="Generate PDF Report",
            height=40,
            command=self.download_student_report
        ).grid(row=8, column=0, sticky="ew", pady=10)

        # Result display
        self.result_display = ctk.CTkTextbox(
            self.main_frame,
            height=220
        )
        self.result_display.grid(row=9, column=0, sticky="nsew", pady=15)

        self.load_student_marks(
            self.student_dropdown.get()
        )

    # ---------------- SAVE MARKS ----------------

    def save_student_marks(self):

        student_key = self.student_dropdown.get()
        subject_key = self.subject_dropdown.get()

        student_id = self.student_options[student_key]
        subject = self.subject_options[subject_key]

        try:
            marks = float(self.marks_entry.get())

            # Check whether marks already exist
            connection = None

            from database.db_manager import get_connection

            connection = get_connection()

            try:
                existing = connection.execute(
                    """SELECT 1 FROM marks
                       WHERE student_id = ? AND subject_id = ?""",
                    (student_id, subject["subject_id"])
                ).fetchone()
            finally:
                connection.close()

            if existing:
                update_marks(
                    student_id,
                    subject["subject_id"],
                    marks
                )
            else:
                add_marks(
                    student_id,
                    subject["subject_id"],
                    marks
                )

            messagebox.showinfo(
                "Success",
                "Marks saved successfully!"
            )

            self.marks_entry.delete(0, "end")
            self.load_student_marks(student_key)

        except ValueError as error:
            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Database Error",
                "Marks already exist for this student and subject."
            )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Database Error",
                str(error)
            )

    # ---------------- LOAD STUDENT RESULT ----------------

    def load_student_marks(self, student_key):

        student_id = self.student_options[student_key]

        try:
            result = get_student_result(student_id)

            self.result_display.configure(state="normal")
            self.result_display.delete("1.0", "end")

            self.result_display.insert(
                "end",
                f'Student: {result["student_name"]}\n'
            )

            self.result_display.insert("end", "-" * 45 + "\n")

            for subject in result["subjects"]:

                self.result_display.insert(
                    "end",
                    f'{subject["subject"]}: '
                    f'{subject["marks_obtained"]}/'
                    f'{subject["max_marks"]} '
                    f'({subject["status"]})\n'
                )

            self.result_display.insert("end", "\n")
            self.result_display.insert(
                "end",
                f'Total: {result["total_obtained"]}/'
                f'{result["total_maximum"]}\n'
            )

            self.result_display.insert(
                "end",
                f'Percentage: {result["percentage"]}%\n'
            )

            self.result_display.insert(
                "end",
                f'Grade: {result["grade"]}\n'
            )

            self.result_display.insert(
                "end",
                f'Result: {result["result"]}\n'
            )

            self.result_display.configure(state="disabled")

        except ValueError:
            self.result_display.configure(state="normal")
            self.result_display.delete("1.0", "end")
            self.result_display.insert(
                "end",
                "No marks have been entered for this student yet."
            )
            self.result_display.configure(state="disabled")


    # ---------------- ANALYTICS PAGE ----------------

    def show_analytics(self):
        self.clear_main_frame()

        heading = ctk.CTkLabel(
            self.main_frame,
            text="Dashboard Analytics",
            font=("Arial", 30, "bold")
        )
        heading.grid(row=0, column=0, sticky="w", pady=(5, 20))

        # Get summary statistics
        connection = get_connection()

        try:
            total_students = connection.execute(
                "SELECT COUNT(*) FROM students"
            ).fetchone()[0]

            total_subjects = connection.execute(
                "SELECT COUNT(*) FROM subjects"
            ).fetchone()[0]

            total_entries = connection.execute(
                "SELECT COUNT(*) FROM marks"
            ).fetchone()[0]

            subject_averages = connection.execute("""
                SELECT
                    s.subject_name,
                    AVG(m.marks_obtained * 100.0 / s.max_marks)
                FROM marks m
                JOIN subjects s
                    ON m.subject_id = s.subject_id
                GROUP BY s.subject_id, s.subject_name
                ORDER BY s.subject_name
            """).fetchall()

            pass_fail = connection.execute("""
                SELECT
                    SUM(CASE
                        WHEN m.marks_obtained >= s.max_marks * 0.40
                        THEN 1 ELSE 0
                    END),
                    SUM(CASE
                        WHEN m.marks_obtained < s.max_marks * 0.40
                        THEN 1 ELSE 0
                    END)
                FROM marks m
                JOIN subjects s
                    ON m.subject_id = s.subject_id
            """).fetchone()

        finally:
            connection.close()

        passed = pass_fail[0] or 0
        failed = pass_fail[1] or 0

        # Statistics cards
        stats_frame = ctk.CTkFrame(self.main_frame)
        stats_frame.grid(
            row=1, column=0, sticky="ew", pady=10
        )
        stats_frame.grid_columnconfigure(
            (0, 1, 2), weight=1
        )

        statistics = [
            ("Total Students", total_students),
            ("Total Subjects", total_subjects),
            ("Marks Entries", total_entries)
        ]

        for col, (label, value) in enumerate(statistics):
            card = ctk.CTkFrame(stats_frame)
            card.grid(
                row=0, column=col,
                padx=10, pady=10, sticky="ew"
            )

            ctk.CTkLabel(
                card,
                text=label,
                font=("Arial", 15)
            ).pack(pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=str(value),
                font=("Arial", 28, "bold")
            ).pack(pady=(5, 15))

        # Charts
        chart_frame = ctk.CTkFrame(self.main_frame)
        chart_frame.grid(
            row=2, column=0,
            sticky="nsew", pady=15
        )

        self.main_frame.grid_rowconfigure(2, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        figure = Figure(figsize=(10, 4), dpi=100)

        # Subject average chart
        ax1 = figure.add_subplot(121)

        if subject_averages:
            names = [row[0] for row in subject_averages]
            averages = [row[1] for row in subject_averages]

            ax1.bar(names, averages)
            ax1.set_title("Average Marks by Subject")
            ax1.set_ylabel("Average Percentage")
            ax1.set_ylim(0, 100)
            ax1.tick_params(axis="x", rotation=30)
        else:
            ax1.text(
                0.5, 0.5,
                "No marks available",
                ha="center", va="center"
            )
            ax1.set_title("Average Marks by Subject")

        # Pass/fail chart
        ax2 = figure.add_subplot(122)

        if passed + failed > 0:
            ax2.pie(
                [passed, failed],
                labels=["PASS", "FAIL"],
                autopct="%1.1f%%",
                startangle=90
            )
            ax2.set_title("Pass vs Fail Records")
        else:
            ax2.text(
                0.5, 0.5,
                "No results available",
                ha="center", va="center"
            )
            ax2.set_title("Pass vs Fail Records")

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=chart_frame
        )
        canvas.draw()
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Refresh button
        refresh_button = ctk.CTkButton(
            self.main_frame,
            text="Refresh Analytics",
            height=40,
            command=self.show_analytics
        )
        refresh_button.grid(
            row=3, column=0,
            sticky="e", pady=10
        )
        
        
    def download_student_report(self):
        try:
            # Get the currently selected student
            student_key = self.student_dropdown.get()

            # Convert the selection into the student's database ID
            student_id = self.student_options[student_key]

            # Generate the PDF
            pdf_path = generate_student_report(student_id)

            messagebox.showinfo(
                "Report Generated",
                f"PDF report saved successfully!\n\n{pdf_path}"
            )

            os.startfile(str(pdf_path))

        except ValueError as error:
            messagebox.showerror(
                "Cannot Generate Report",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Could not generate PDF:\n{error}"
            )


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    app = StudentManagementApp()
    app.mainloop()
