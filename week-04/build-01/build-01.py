"""Build 01 - Looping Through Lists

Run this file:  python build-01.py
"""


# --- Conditional Example ---

animals = ["cat", "duck", "elephant", "dog", "hamster"]

for animal in animals:
    if animal == "duck":
        print(animal.upper())
    else:
        print(animal.title())


print()


# --- Without a Conditional Loop ---

sides = [1, 2, 3, 4, 5, 6]

for side in sides:
    print(side)


print()


# --- Checking for Inequalities ---

age = int(input("You must be 18 or older to purchase this game. How old are you? "))

if age < 18:
    print("\nYou are under 18. You are not allowed to purchase the game.\n")
else:
    print("\nYou can now proceed with checkout.\n")

print()

# --- Checking for Multiple Conditions ---

age_estimate = int(input("Please enter your age: "))

if age_estimate >= 0 and age_estimate < 10:
    print("You are in the 0 to 9 age group.")

elif age_estimate >= 10 and age_estimate < 60:
    print("You are in the 10 to 59 age group.")

elif age_estimate >= 60 and age_estimate < 100:
    print("You are in the 60 to 99 age group.")

elif age_estimate >= 100:
    print("You are 100 or older.")

else:
    print("Please enter a valid age.")

