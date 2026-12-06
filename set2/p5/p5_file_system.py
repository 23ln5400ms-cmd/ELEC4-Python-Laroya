
# Name: HEART C. LAROYA
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 4, 2026

FILE_NAME = "students.txt"


# Load existing student records from the file
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    }
                    students.append(student)

    except FileNotFoundError:
        print("No existing records found. Starting with an empty list.")

    return students


# Save all student records to the file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


# Add a new student
def add_student(students):
    student_id = input("Enter Student ID: ")

    if any(student["id"] == student_id for student in students):
        print("Student ID already exists.")
        return

    name = input("Enter Full Name: ")
    course = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))

        if average < 0 or average > 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid input. Please enter a number for the average.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    })

    save_students(students)
    print("Student added successfully!")


# Display all student records
def display_students(students):
    if not students:
        print("No student records available.")
        return

    print("\n--- STUDENT RECORDS ---")

    for student in students:
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']}")
        print("------------------------")


# Search for a student using Student ID
def search_student(students):
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']}")
            return

    print("Student not found.")


# Update an existing student's information
def update_student(students):
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("Leave a field blank to keep its current value.")

            name = input("Enter New Full Name: ")
            course = input("Enter New Course/Section: ")
            average_input = input("Enter New General Average: ")

            if name:
                student["name"] = name

            if course:
                student["course"] = course

            if average_input:
                try:
                    average = float(average_input)

                    if average < 0 or average > 100:
                        print("Average must be between 0 and 100.")
                        return

                    student["average"] = average

                except ValueError:
                    print("Invalid average. Update cancelled.")
                    return

            save_students(students)
            print("Student information updated successfully!")
            return

    print("Student not found.")


# Main program menu
def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            save_students(students)
            print("Records saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
