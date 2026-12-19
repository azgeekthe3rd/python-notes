"""Week 4 - Lab solutions.

Only read this after you have attempted the lab yourself.

There is more than one correct way to write most of these. If yours
produces the right output by a different route, yours is also correct.
"""

# =============================================================================
# Task 1 - Conditional looping
# =============================================================================

animals = ['cat', 'duck', 'elephant', 'dog', 'hamster']

for animal in animals:
    if animal == 'duck':
        print(animal.upper())
    else:
        print(animal.title())


# =============================================================================
# Task 2 - if, elif, and else
# =============================================================================

grade = 75

if grade > 100 or grade < 0:
    result = 'Invalid grade'
elif grade >= 70:
    result = 'First Class'
elif grade >= 60:
    result = 'Upper Second Class (2:1)'
elif grade >= 50:
    result = 'Lower Second Class (2:2)'
elif grade >= 40:
    result = 'Third Class'
else:
    result = 'Fail'

print(f"Grade: {grade}% - {result}")


# =============================================================================
# Task 3 - Filtering a list
# =============================================================================

grades = [27, 33, 15, 96, 45, 55, 87]
passed = []

for grade in grades:
    if grade >= 50:
        passed.append(grade)

print("The students who passed scored:")
print(passed)


# =============================================================================
# Task 4 - Empty-list check
# =============================================================================

cars = []
groceries = ['apples', 'oranges', 'pineapples', 'bananas']

if not cars:
    print("There are no cars available inside the list.")
else:
    print(f"There are cars inside the list: {cars}")

if not groceries:
    print("There are no groceries available.")
else:
    print(f"Here are the groceries we have: {groceries}")


# =============================================================================
# Task 5 - Checking across multiple lists
# =============================================================================

available_toppings = ['cheese', 'lettuce', 'tomatoes', 'mayonnaise', 'ketchup', 'mustard']
requested_toppings = ['onions', 'lettuce', 'ketchup']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")

print("\nYour order is now complete.")


# =============================================================================
# Task 6 - Removing duplicates
# =============================================================================

emails = [
    'alice@example.com',
    'bob@example.com',
    'alice@example.com',
    'carol@example.com',
    'bob@example.com',
]
cleaned_emails = []

for email in emails:
    if email not in cleaned_emails:
        cleaned_emails.append(email)

print(f"Here is the filtered list: {cleaned_emails}")