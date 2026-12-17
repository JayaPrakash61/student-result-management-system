student = {}

while True:
    print("Student Result Management System")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        name = input("Enter student name:")
        mark = int(input("Enter marks:"))
        student[name] = mark
        print(f"{name} Successfully Added!")

    elif choice == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():
                print(name,":", marks)


    elif choice == "3":
        name = input("Enter student name: ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("PASS")
            else:
                print("FAIL")
        else:
            print("Student Not Found!")

    elif choice == "4":
        print("Exiting....")
        break

    else:
        print("Invalid input! Please try again.")
