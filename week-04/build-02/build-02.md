# Build 02 — `if`, `elif` and `else` statements.

## Simple `if` statements:

From the previous build here is an example. We had seen some examples relating to `if` statements. However, now we will take a deeper dive into how we can implement them in real life scenarios. We will start with a simple example:

```python
Grade = 65

if Grade < 50:
    print("You have failed")
else:
    print("You have passed")
```

Output:

```bash
$ python3 main.py
You have passed
```

## Simple `if-else` statement:
In this example we will use an if-else statement. We have done it in the previous lesson, but it's good to look at it again. Say you would like to highlight the word: **"apple"** from a list named: **"fruits"** and tidy up the first letter of everything in a list by capitalizing the first letter in a list. You can do so by doing the following:

```python
fruits = ['apple', 'orange', 'banana', 'pineapple', 'tomato']

for fruit in fruits:
    if fruit == "apple":
        print(fruit.upper())
    else:
        print(fruit.title())
```


```bash
$ python3 main.py
APPLE
Orange
Banana
Pineapple
Tomato
```


# The purpose behind `elif` statements and when to use them.
Now you are probably asking yourself what elif statements are and the purpose of them. **Elif** statements in short stand for **else-if**; if the first condition is false we move onto the next **else-if** statement. It wouldn't really make much sense in writing until we start showing proper examples and how to implement them.

```python
temp = 5

if temp <= 0:
    print("Freezing")
elif temp < 15:
    print("Chilly")
else:
    print("Warm")
```

Output:

```bash
$ python3 main.py
Chilly
```

The else statement in this case works as a fallback system. If no conditions are met we can simply fallback into the default option.

## Combining Everything We Learned
Say you were hired to set up an automated system for a university. The purpose of that system is to email the students once the grades are ready to send it to them via **email** and letting them know if they have passed or not with their grade included. How would you go about that? Obviously in this example, we're just printing the output instead of sending a real email.


```python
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
```

Output:

```bash
Enter the student's name: Az
Enter the student's email: example@gmail.com   
Enter the student's grade: 75               

To: example@gmail.com
Subject: University Examination Results

Dear Az,

Your examination results are now available.

Grade: {grade}%
Classification: First Class
Status: Passed

Kind regards,
University Examination Office
```