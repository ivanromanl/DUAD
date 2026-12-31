"""Display the menu and handle the user's choices."""

import actions
import data


def ask_choice():
    print("""
Student Management System
1. Add a student
2. Show all students
3. Show the top three students
4. Show the group average
5. Export students to CSV
6. Import students from CSV
7. Delete a student
8. Show students with failing grades
0. Exit""")
    while True:
        choice = input("Choose an option: ").strip()
        if choice in ("0", "1", "2", "3", "4", "5", "6", "7", "8"):
            return choice
        print("Invalid option. Enter a number from 0 to 8.")


def confirm(message):
    return input(f"{message} (y/n): ").strip().lower() in ("y", "yes")


def run_menu():
    students = []
    unsaved = False
    while True:
        choice = ask_choice()
        if choice == "0":
            if unsaved and not confirm("Exit without saving changes?"):
                continue
            print("Goodbye!")
            break

        if not students and choice in ("2", "3", "4", "7", "8"):
            print("No students registered.")
            continue

        if choice == "1":
            if actions.add_student(students):
                unsaved = True
        elif choice == "2":
            actions.show_students(students)
        elif choice == "3":
            actions.show_top_three(students)
        elif choice == "4":
            actions.show_group_average(students)
        elif choice == "5":
            if not students and not unsaved:
                print("No students to export.")
                continue
            if data.CSV_PATH.exists() and not confirm("Replace students.csv?"):
                continue
            if data.export_students(students):
                unsaved = False
        elif choice == "6":
            imported = data.import_students()
            if imported is None:
                continue
            if unsaved and not confirm("Replace unsaved changes with CSV data?"):
                continue
            students = imported
            unsaved = False
            print(f"Imported {len(students)} students.")
        elif choice == "7":
            if actions.delete_student(students):
                unsaved = True
        elif choice == "8":
            actions.show_failing_students(students)
