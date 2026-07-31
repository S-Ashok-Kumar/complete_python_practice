"""
🎯 Project: Student Grade Management System
🌍 Real-world Scenario
A school wants a simple program to store a student's details and determine whether they passed or failed.

Requirements
Create a class named Student.
Instance Variables
student_name
student_id
marks

Methods
1. display_details()
Print:
Student Name: Ashok
Student ID: 101
Marks: 78

2. calculate_result()
Use the following rules:
Marks < 0 or > 100
Invalid Marks

Marks >= 35
Result: Pass

Marks < 35
Result: Fail

Sample Output:

Input
Name: Ashok
ID: 101
Marks: 78

Output
Student Name: Ashok
Student ID: 101
Marks: 78
Result: Pass
----------------------------------
⭐ Bonus Challenge
Add another method:

calculate_grade()
Rules:
Marks	    Grade
90–100	    A
75–89	    B
60–74	    C
35–59	    D
Below 35	F

Print:
Grade: B
"""

class Students:

    def __init__(self, s_name, s_id, mark):
        self.name = s_name
        self.id = s_id
        self.marks = mark

    def display_details(self):
        print("Student Name: ", self.name)
        print("Student Id: ", self.id)
        print("Marks: ", self.marks)

    def calculate_result(self):
        if self.marks < 0 or self.marks > 100:
            print("Invalid Marks")
        elif self.marks >= 35:
            print("Result: Pass")
        else:
            print("Result: Fail")

    def calculate_grade(self):
        if 90 <= self.marks <= 100:
            print("Grade: A")
        elif 75 <= self.marks <= 89:
            print("Grade: B")
        elif 60 <= self.marks <= 74:
            print("Grade: C")
        elif 35 <= self.marks <= 59:
            print("Grade: D")
        elif 0<= self.marks <= 34:
            print("Grade: F")


student_name = input("-----Student Name: ")
student_id = int(input("-----Student Id: "))
marks = int(input("-----Marks: "))

obj = Students(student_name, student_id, marks)
obj.display_details()
obj.calculate_result()
obj.calculate_grade()