class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def __str__(self):
        return f"{self.name} - Age: {self.age} - Marks: {self.marks}"

    def has_passed(self):
        return self.marks >= 40

    def update_marks(self, new_marks):
        self.marks = new_marks

    def get_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"

students = []

students.append(Student("Yash", 17, 95))
students.append(Student("John", 19, 82))
students.append(Student("Andrea", 18, 74))

def get_valid_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number
            else:
                print(f"Enter a number between {minimum} and {maximum}.")

        except ValueError:
            print("Please enter a number.")

def add_student():
    print("Enter details for student")

    name = input("Enter student name: ")

    age = get_valid_number(
        "Enter student age: ", 
        5, 
        100
    )

    marks = get_valid_number(
        "Enter student marks: ", 
        0, 
        100
    )

    students.append(Student(name, age, marks))

def view_students():

    if not students:
        print("No students found. Please add students first.")
        return

    print("Student details: ")

    for i, student in enumerate(students, start=1):
        print("Student details:", i)
        print(student)
        print("Grade:", student.get_grade())
        print("Passed:", student.has_passed())
        print()

def search_student():
    search_name = input("Enter student name to search: ")

    for student in students:
        if search_name == student.name:
            print("Student found:")
            print(student)
            print("Grade:", student.get_grade())
            print("Passed:", student.has_passed())
            return

    print("Student not found.")

def update_marks():
    update_name = input("Enter student name: ")

    new_marks = get_valid_number(
        "Enter new marks: ",
        0,
        100
    )

    for student in students:
        if update_name == student.name:
            student.update_marks(new_marks)
            print("Marks updated successfully.")
            return

    print("Student not found.")

def delete_student():
    delete_name = input("Enter student name to delete: ")

    for student in students:
        if delete_name == student.name:
            students.remove(student)
            print("Student deleted successfully")
            return
        
    print("Student not found")

while True:

    print("""
===== Student Management System =====
1. Add Student
2. View Students
3. Search Student
4. Update Marks
5. Delete Student
6. Exit
""")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_marks()
            
    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting the program...")
        break
        
    else:
        print("Invalid choice. Please try again.")