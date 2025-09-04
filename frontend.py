# frontend.py - handles user interface

import backend

def show_menu():
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Remove Student")
    print("4. Exit")

def run():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            age = input("Enter student age: ")
            student = backend.add_student(name, age)
            print(f"Student added: {student}")

        elif choice == "2":
            students = backend.view_students()
            if students:
                print("\nStudent List:")
                for i, s in enumerate(students, start=1):
                    print(f"{i}. {s['name']} (Age: {s['age']})")
            else:
                print("No students found.")

        elif choice == "3":
            students = backend.view_students()
            if students:
                for i, s in enumerate(students, start=1):
                    print(f"{i}. {s['name']} (Age: {s['age']})")
                idx = int(input("Enter number to remove: ")) - 1
                removed = backend.remove_student(idx)
                if removed:
                    print(f"Removed: {removed['name']}")
                else:
                    print("Invalid number.")
            else:
                print("No students to remove.")

        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
