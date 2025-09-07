class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, regno, percentage):
        self.regno = regno
        self.percentage = percentage
        super().__init__(name, age)

    def display(self):
        print(f"Name:{self.name}\nAge:{self.age}\nRollno:{self.regno}\nPercentage:{self.percentage}")

# Inputs
name = input("Enter the student name:\n")
age = int(input("Enter the student age:\n"))
regno = input("Enter the student rollno:\n")
percentage = float(input("Enter the student percentage:\n"))

# Object creation and display
student_obj = Student(name, age, regno, percentage)
student_obj.display()
