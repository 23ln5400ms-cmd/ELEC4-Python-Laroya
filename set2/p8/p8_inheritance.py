
# Name: Heart C. Laroya
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name}. I am {self.age} years old.")


# Student inherits from Person
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override the introduce method
    def introduce(self):
        print(
            f"Hello! I am {self.name}, a student. "
            f"I am {self.age} years old."
        )
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")


# Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    # Override the introduce method
    def introduce(self):
        print(
            f"Hello! I am {self.name}, a teacher. "
            f"I am {self.age} years old."
        )
        print(f"Subject: {self.subject}")
        print(f"Years of Experience: {self.years_experience}")


def main():
    print("======================================")
    print("   P8 - INHERITANCE AND POLYMORPHISM")
    print("   Name: Heart C. Laroya")
    print("   Section: IV-BSIT B")
    print("======================================")

    # Create objects from different classes.
    person1 = Person("Cj Laroya", 20)
    student1 = Student("Ella Laroya", 19, "2026-002", "BSIT")
    teacher1 = Teacher("Mr. Santos", 35, "Programming", 10)

    # Store different objects in one list.
    people = [person1, student1, teacher1]

    # Demonstrate polymorphism.
    print("\nINTRODUCTION OF DIFFERENT PEOPLE")
    print("--------------------------------------")

    for person in people:
        person.introduce()
        print("--------------------------------------")


if __name__ == "__main__":
    main()


# Explanation:
# This program demonstrates inheritance because Student and Teacher
# inherit the common attributes and method from the Person class.
# The super() function calls the constructor of the parent class.
# It also demonstrates polymorphism because each class has its own
# version of the introduce() method. When the loop calls introduce(),
# each object displays a different introduction based on its class.
