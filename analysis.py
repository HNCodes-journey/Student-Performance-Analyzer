
def class_average(students):

    if not students:
        return None

    total_marks = sum(student["marks"] for student in students)

    return total_marks / len(students)


def highest_score(students):

    if not students:
        return None

    return max(students, key=lambda x: x["marks"])


def lowest_score(students):

    if not students:
        return None

    return min(students, key=lambda x: x["marks"])


def pass_fail(students):

    if not students:
        print("No student records available.")
        return

    passed = list(filter(lambda x: x["marks"] >= 50, students))
    failed = list(filter(lambda x: x["marks"] < 50, students))

    print("\nPassed Students:")
    for student in passed:
        print(student["name"])

    print("\nFailed Students:")
    for student in failed:
        print(student["name"])


def grade_assignment(students):

    if not students:
        print("No student records available.")
        return

    for student in students:

        marks = student["marks"]

        if marks >= 80:
            grade = "A"
        elif marks >= 70:
            grade = "B"
        elif marks >= 60:
            grade = "C"
        elif marks >= 50:
            grade = "D"
        else:
            grade = "F"

        print(f"{student['name']} received grade {grade}.")


def rank_students(students):

    if not students:
        print("No student records available.")
        return

    ranked_students = sorted(
        students,
        key=lambda x: x["marks"],
        reverse=True
    )

    for i, student in enumerate(ranked_students, start=1):
        print(
            f"Rank {i}: {student['name']} "
            f"with marks {student['marks']}"
        )
