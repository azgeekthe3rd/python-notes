"""Build 04 - Applying the loop to multiple lists


Run this file:  python build-04.py
"""


# --- Example 4.041 ---

available_toppings = [
    'cheese', 'lettuce', 'tomatoes', 'mayonnaise',
    'ketchup', 'mustard', 'extra patty',
]
requested_toppings = ['onions', 'lettuce', 'ketchup']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")

print("\nYour order is now complete.")

print()


# --- Removing Duplicates ---


emails = [
    "alice@example.com",
    "bob@example.com",
    "alice@example.com",
    "carol@example.com",
    "bob@example.com",
]

cleaned_emails = []

print(f"Here is the email list that needs fixing: {emails}")

for email in emails:
    if email not in cleaned_emails:
        cleaned_emails.append(email)



print(f"\nHere is this filtered list: {cleaned_emails}")


print()


# --- Extra Example ---

raw_tags = ["python", "  ", "", "loops", "git"]
tags = []

for tag in raw_tags:
    cleaned = tag.strip()
    if not cleaned:
        continue
    tags.append(cleaned)

print(tags)

