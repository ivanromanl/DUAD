"""Save and load student records in a CSV file beside this module."""

import csv
from pathlib import Path

from actions import SUBJECTS, find_student, is_valid_name, is_valid_section, parse_grade

CSV_PATH = Path(__file__).with_name("students.csv")
FIELDS = ["name", "section", *SUBJECTS]


def export_students(students):
    temporary = CSV_PATH.with_suffix(".csv.tmp")
    try:
        with temporary.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(students)
        temporary.replace(CSV_PATH)
    except (OSError, csv.Error) as error:
        print(f"Could not export students: {error}")
        return False

    print(f"Exported {len(students)} students to {CSV_PATH}")
    return True


def validate_row(row, students):
    if None in row or None in row.values():
        raise ValueError("Incorrect number of fields.")

    name = " ".join(row["name"].split())
    section = row["section"].strip().upper()
    if not is_valid_name(name) or not is_valid_section(section):
        raise ValueError("Invalid name or section.")
    if find_student(students, name, section):
        raise ValueError("Duplicate student.")

    student = {"name": name, "section": section}
    for subject in SUBJECTS:
        student[subject] = parse_grade(row[subject])
    return student


def import_students():
    students = []
    try:
        with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, strict=True)
            if reader.fieldnames != FIELDS:
                raise ValueError("Unexpected CSV header.")
            for row in reader:
                students.append(validate_row(row, students))
        return students
    except FileNotFoundError:
        print("No students.csv found. Export students first.")
    except (OSError, csv.Error, ValueError) as error:
        print(f"Could not import students: {error}")
    return None
