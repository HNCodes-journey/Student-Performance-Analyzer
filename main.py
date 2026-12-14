
from students import (
    students,
    add_student,
    display_student_records,
    search_student
)

from analysis import (
    class_average,
    highest_score,
    lowest_score,
    pass_fail,
    grade_assignment,
    rank_students
)


def main():

    while True:

        print("\n===== Student Performance Analyzer =====")
        print("1. Display Student Records")
        print("2. Add Student")
        print("3. Calculate Class Average")
        print("4. Find Highest Score")
        print("5. Find Lowest Score")
        print("6. Check Pass/Fail")
        print("7. Assign Grades")
        print("8. Rank Students")
        print("9. Search Student")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            display_student_records(students)

        elif choice == "2":

            try:
                name = input("Enter student name: ")
                ID = input("Enter student ID: ")
                marks = int(input("Enter student marks: "))

                add_student(students, name, ID, marks)

            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "3":

            average = class_average(students)

            if average is not None:
                print(f"Class Average: {average:.2f}")
            else:
                print("No student records available.")

        elif choice == "4":

            highest = highest_score(students)

            if highest:
                print(
                    f"Highest Score: {highest['marks']} "
                    f"by {highest['name']}"
                )
            else:
                print("No student records available.")

        elif choice == "5":

            lowest = lowest_score(students)

            if lowest:
                print(
                    f"Lowest Score: {lowest['marks']} "
                    f"by {lowest['name']}"
                )
            else:
                print("No student records available.")

        elif choice == "6":

            pass_fail(students)

        elif choice == "7":

            grade_assignment(students)

        elif choice == "8":

            rank_students(students)

        elif choice == "9":

            ID = input("Enter student ID: ")
            student = search_student(students, ID)

            if student:
                print(
                    f"Found: {student['name']} | "
                    f"ID: {student['ID']} | "
                    f"Marks: {student['marks']}"
                )
            else:
                print("Student not found.")

        elif choice == "10":

            print("Thank you for using Student Performance Analyzer!")
            break

        else:

            print("Invalid choice. Please select 1-10.")


if __name__ == "__main__":
    main()
