
students = [
    {"name": "Ali", "ID": "001", "marks": 85},
    {"name": "Ahmed", "ID": "002", "marks": 45},
    {"name": "Sara", "ID": "003", "marks": 92},
]


def add_student(students, name, ID, marks):

    name = name.strip()
    ID = ID.strip()

    if not name:
        raise ValueError("Student name cannot be empty.")

    if not ID:
        raise ValueError("Student ID cannot be empty.")

    if any(student["ID"] == ID for student in students):
        raise ValueError("Student ID already exists.")

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    students.append({
        "name": name,
        "ID": ID,
        "marks": marks
    })

    print("Student added successfully.")


def display_student_records(students):

    if not students:
        print("No student records available.")
        return

    for student in students:
        print(
            f"Name: {student['name']}, "
            f"ID: {student['ID']}, "
            f"Marks: {student['marks']}"
        )


def search_student(students, ID):

    ID = ID.strip()

    for student in students:
        if student["ID"] == ID:
            return student

    return None
