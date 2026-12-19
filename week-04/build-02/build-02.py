"""Build 02 - `if`, `elif` and `else` statements.

Run this file:  python build-02.py
"""

# --- Simple `if` statements ---

Grade = 65

if Grade < 50:
    print("You have failed")
else:
    print("You have passed")

print()





# --- Simple `if-else` statement ---

fruits = ['apple', 'orange', 'banana', 'pineapple', 'tomato']

for fruit in fruits:
    if fruit == "apple":
        print(fruit.upper())
    else:
        print(fruit.title())

print()




# --- The purpose behind `elif` statements and when to use them --- 


temp = 5

if temp <= 0:
    print("Freezing")
elif temp < 15:
    print("Chilly")
else:
    print("Warm")


print()




# --- Combining Everything We Learned ---

student_name = input("Enter the student's name: ")
student_email = input("Enter the student's email: ")
grade = int(input("Enter the student's grade: "))

if grade > 100 or grade < 0:
    result = "Invalid grade"
    status = "Invalid"
elif grade >= 70:
    result = "First Class"
    status = "Passed"
elif grade >= 60:
    result = "Upper Second Class (2:1)"
    status = "Passed"
elif grade >= 50:
    result = "Lower Second Class (2:2)"
    status = "Passed"
elif grade >= 40:
    result = "Third Class"
    status = "Passed"
else:
    result = "Fail"
    status = "Failed"

if 0 <= grade <= 100:
    print(f"""
To: {student_email}
Subject: University Examination Results

Dear {student_name},

Your examination results are now available.

Grade: {grade}%
Classification: {result}
Status: {status}

Kind regards,
University Examination Office
""")
else:
    print("Invalid grade. Please enter a number between 0 and 100.")