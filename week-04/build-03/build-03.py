"""Build 03 - Empty-list checks, and filtering and updating items in a loop.


Run this file:  python build-03.py
"""


# --- Filtering and Updating items in a list ---

grades = [27, 33, 15, 96, 45, 55, 87]
passed = []

for grade in grades:
    if grade >= 50:
        passed.append(grade)

print("The students who passed scored: ")
print(passed)

print()


# --- Extra Example ---

names = ["sam", "alex", "sam"]
fixed = []

for name in names:
    if name == "sam":
        fixed.append("Sam")
    else:
        fixed.append(name)

print(fixed)

print()




# --- Empty list checks ---

groceries = ['apples', 'oranges', 'pineapples', 'bananas']

cars = []


if not cars:
    print("There are no cars available inside the list\n")
else:
    print(f"There are cars inside the list: {cars}")


if not groceries:
    print("There are no groceries available")
else:
    print(f"Here are the groceries we have: {groceries}")
