"""Register students, calculate averages, and display grade reports."""

import re

SUBJECTS = ("Spanish", "English", "Social Studies", "Science")


def is_valid_name(name):
    return any(char.isalpha() for char in name) and all(
        char.isalpha() or char in " '-’" for char in name
    )


def is_valid_section(section):
    return re.fullmatch(r"[1-9][0-9]?[A-Z]", section) is not None


def find_student(students, name, section):
    for student in students:
        if student["name"].casefold() == name.casefold() and student["section"] == section:
            return student
    return None


def ask_identity():
    while True:
        name = " ".join(input("Full name: ").split())
        if is_valid_name(name):
            break
        print("Enter a name with letters and no numbers.")

    while True:
        section = input("Section (e.g. 11B): ").strip().upper()
        if is_valid_section(section):
            return name, section
        print("Use a section such as 7A or 11B.")


def parse_grade(value):
    grade = float(value)
    if not 0 <= grade <= 100:
        raise ValueError("Grade out of range.")
    return grade


def ask_grade(subject):
    while True:
        try:
            return parse_grade(input(f"{subject} grade (0-100): "))
        except ValueError:
            print("Enter a number from 0 to 100.")


def add_student(students):
    name, section = ask_identity()
    if find_student(students, name, section):
        print("This student is already registered in that section.")
        return False

    student = {"name": name, "section": section}
    for subject in SUBJECTS:
        student[subject] = ask_grade(subject)
    students.append(student)
    print("Student added.")
    return True


def average(student):
    return sum(student[subject] for subject in SUBJECTS) / len(SUBJECTS)


def show_students(students):
    for student in students:
        print(f"\n{student['name']} ({student['section']})")
        for subject in SUBJECTS:
            print(f"  {subject}: {student[subject]}")
        print(f"  Average: {average(student):.2f}")


def show_top_three(students):
    ranked = sorted(students, key=average, reverse=True)
    for rank, student in enumerate(ranked[:3], start=1):
        print(f"{rank}. {student['name']} ({student['section']}) - {average(student):.2f}")


def show_group_average(students):
    total = sum(average(student) for student in students)
    print(f"Group average: {total / len(students):.2f}")


def show_failing_students(students):
    found = False
    for student in students:
        failures = []
        for subject in SUBJECTS:
            if student[subject] < 60:
                failures.append(f"{subject}: {student[subject]}")
        if failures:
            found = True
            print(f"{student['name']} ({student['section']}) - {', '.join(failures)}")
    if not found:
        print("No failing grades.")


def delete_student(students):
    name, section = ask_identity()
    student = find_student(students, name, section)
    if not student:
        print("Student not found.")
        return False

    answer = input(f"Delete {student['name']} ({section})? (y/n): ")
    if answer.strip().lower() not in ("y", "yes"):
        print("Deletion canceled.")
        return False

    students.remove(student)
    print("Student deleted.")
    return True
