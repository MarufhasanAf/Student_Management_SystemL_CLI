import json

class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = int(age)
        self.address = address

    def display_person_info(self):
        print(f"Name: {self.name}\nAge: {self.age}\nAddress: {self.address}")


class Student(Person):
    def __init__(self, name, age, address, student_id):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.grades = {}     
        self.courses = []     

    def add_grade(self, course, grade):
        if course.course_code in [c.course_code for c in self.courses]:
            self.grades[course.course_code] = grade
            print(f"Grade {grade} added for {self.name} in {course.course_name}.")
        else:
            print(f"{self.name} is not enrolled in {course.course_name}.")

    def enroll_course(self, course):
        if course.course_code not in [c.course_code for c in self.courses]:
            course.add_student(self)
            self.courses.append(course)
            print(f"{self.name} enrolled in {course.course_name}.")
        else:
            print(f"{self.name} is already enrolled in {course.course_name}.")

    def display_student_info(self):
        print("\nStudent Information:")
        print(f"Name: {self.name}")
        print(f"ID: {self.student_id}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"Enrolled Courses: {[c.course_name for c in self.courses]}")


        grade_display = {}
        for c in self.courses:
            if c.course_code in self.grades:
                grade_display[c.course_name] = self.grades[c.course_code]

        print(f"Grades: {grade_display}")


class Course:
    def __init__(self, course_name, course_code, instructor):
        self.course_name = course_name
        self.course_code = course_code
        self.instructor = instructor
        self.students = [] 

    def add_student(self, student):
        if student.student_id not in [s.student_id for s in self.students]:
            self.students.append(student)

    def display_course_info(self):
        print("\nCourse Information:")
        print(f"Course Name: {self.course_name}")
        print(f"Code: {self.course_code}")
        print(f"Instructor: {self.instructor}")
        print("Enrolled Students:")
        for s in self.students:
            print(f" - {s.name} ({s.student_id})")


# Data Storage
students = []
courses = []



# File Handaling
def save_data():
    data = {
        "students": [
            {
                "name": s.name,
                "age": s.age,
                "address": s.address,
                "student_id": s.student_id,
                "grades": s.grades,
                "courses": [c.course_code for c in s.courses],
            }
            for s in students
        ],
        "courses": [
            {
                "course_name": c.course_name,
                "course_code": c.course_code,
                "instructor": c.instructor,
                "students": [s.student_id for s in c.students],
            }
            for c in courses
        ],
    }
    with open("sms_data.json", "w") as f:
        json.dump(data, f, indent=4)
    print("All student and course data saved successfully.")


def load_data():
    global students, courses
    try:
        with open("sms_data.json", "r") as f:
            data = json.load(f)

        students = [
            Student(s["name"], s["age"], s["address"], s["student_id"])
            for s in data["students"]
        ]
        courses = [
            Course(c["course_name"], c["course_code"], c["instructor"])
            for c in data["courses"]
        ]

        # Restore enrollments & grades
        for s_data in data["students"]:
            student = next(st for st in students if st.student_id == s_data["student_id"])
            student.grades = s_data["grades"]
            for c_code in s_data["courses"]:
                course = next(c for c in courses if c.course_code == c_code)
                student.courses.append(course)
                course.students.append(student)

        print("Data loaded successfully.")

    except FileNotFoundError:
        print("No saved data found. Starting fresh.")



# CLI Menu
while True:
    print("\n======= Student Management System =======")
    print("1. Add New Student")
    print("2. Add New Course")
    print("3. Enroll Student in Course")
    print("4. Add Grade for Student")
    print("5. Display Student Details")
    print("6. Display Course Details")
    print("7. Save Data to File")
    print("8. Load Data from File")
    print("0. Exit")

    choice = input("Select Option: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        address = input("Enter Address: ")
        s_id = input("Enter Student ID: ")
        if any(s.student_id == s_id for s in students):
            print(f"Student ID {s_id} already exists. Try a different ID.")
            continue

        students.append(Student(name, age, address, s_id))
        print(f"Student {name} (ID: {s_id}) added successfully.")

    elif choice == "2":
        c_name = input("Enter Course Name: ")
        c_code = input("Enter Course Code: ")

        if any(c.course_code == c_code for c in courses):
            print(f"Course Code {c_code} already exists. Try a different code.")
            continue
        instructor = input("Enter Instructor: ")
        courses.append(Course(c_name, c_code, instructor))
        print(f"Course {c_name} (Code: {c_code}) created with instructor {instructor}.")

    elif choice == "3":
        s_id = input("Enter Student ID: ")
        c_code = input("Enter Course Code: ")
        student = next((s for s in students if s.student_id == s_id), None)
        course = next((c for c in courses if c.course_code == c_code), None)
        if student and course:
            student.enroll_course(course)
        else:
            print("Invalid student or course.")

    elif choice == "4":
        s_id = input("Enter Student ID: ")
        c_code = input("Enter Course Code: ")
        grade = input("Enter Grade: ")
        student = next((s for s in students if s.student_id == s_id), None)
        course = next((c for c in courses if c.course_code == c_code), None)
        if student and course:
            student.add_grade(course, grade)
        else:
            print("Invalid student or course.")

    elif choice == "5":
        s_id = input("Enter Student ID: ")
        student = next((s for s in students if s.student_id == s_id), None)
        if student:
            student.display_student_info()
        else:
            print("Invalid student.")

    elif choice == "6":
        c_code = input("Enter Course Code: ")
        course = next((c for c in courses if c.course_code == c_code), None)
        if course:
            course.display_course_info()
        else:
            print("Invalid course.")

    elif choice == "7":
        save_data()

    elif choice == "8":
        load_data()

    elif choice == "0":
        print("Exiting Student Management System. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
