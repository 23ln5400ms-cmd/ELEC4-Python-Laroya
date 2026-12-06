
# Name: Heart C. Laroya
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026


# Student class stores and manages student information.
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = grade  # Private attribute

    def display_info(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.__grade}")

    def update_info(self, name, course):
        self.name = name
        self.course = course

    def get_grade(self):
        return self.__grade

    def update_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print(f"Grade successfully updated to {new_grade}.")
        else:
            print("Invalid grade. Grade must be between 0 and 100.")


# Subject class represents a school subject.
class Subject:
    def __init__(self, subject_name, teacher):
        self.subject_name = subject_name
        self.teacher = teacher

    def display_subject(self):
        print(f"Subject: {self.subject_name}")
        print(f"Teacher: {self.teacher}")


# Section class manages a group of students.
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"\nStudents in Section {self.section_name}")
        print("-----------------------------------")

        for student in self.students:
            student.display_info()
            print("-----------------------------------")


def main():
    print("======================================")
    print("   P7 - STUDENT MANAGEMENT SYSTEM")
    print("   Name: Heart C. Laroya")
    print("   Section: IV-BSIT B")
    print("======================================")

    # Create three student objects.
    student1 = Student("2026-001", "Cj Laroya", "BSIT", 90)
    student2 = Student("2026-002", "Ella Laroya", "BSIT", 88)
    student3 = Student("2026-003", "Heart Laroya", "BSIT", 95)

    # Create a subject object.
    subject = Subject("Object-Oriented Programming", "Mr. Santos")

    print("\nSUBJECT INFORMATION")
    subject.display_subject()

    # Update one student's information.
    print("\nUPDATING STUDENT INFORMATION")
    student2.update_info("Ella Laroya", "BSIT - 2nd Year")
    student2.update_grade(92)

    # Test invalid grade validation.
    print("\nTESTING INVALID GRADE")
    student2.update_grade(150)

    # Create a section and add all three students.
    section = Section("IV-BSIT B")
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display all students.
    section.display_students()


if __name__ == "__main__":
    main()
