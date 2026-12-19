# Build 01 — Looping Through Lists

## Types of Loops: With and Without Conditionals

Let's take a small step forward with a simple example to understand how loops work with and without conditional statements.

A **conditional statement** allows a program to make decisions based on whether a condition is True or False.

When we use a conditional statement inside a loop, the program checks a condition during each iteration and decides which instructions to execute.

In contrast, a loop without a conditional statement simply repeats its instructions without checking additional conditions inside the loop.

Let's look at some examples to understand the difference.

## Conditional Example

In this example, we will use a simple loop that checks whether the current item in a list is **"duck"**.

If the item is `"duck"`, the program will capitalize all its letters using `.upper()`.

Otherwise, the `else` statement will capitalize only the first letter of the remaining items using `.title()`.

Here is an example demonstrating how conditional statements work inside loops.

```python
animals = ["cat", "duck", "elephant", "dog", "hamster"]

for animal in animals:
    if animal == "duck":
        print(animal.upper())
    else:
        print(animal.title())
```

Output:

```bash
$ python3 main.py
Cat
DUCK
Elephant
Dog
Hamster
```

Notice how the program treats `"duck"` differently from the other animals.

This happens because the `if` statement checks each item individually. When the condition is True, `.upper()` is applied. Otherwise, `.title()` is used.

## Without a Conditional Loop

In this example, we will see how a loop works without a conditional statement.

Let's start with a simple list containing the numbers on a die. We will name this list **"sides"**.

```python
sides = [1, 2, 3, 4, 5, 6]

for side in sides:
    print(side)
```

Output:

```bash
$ python3 main.py
1
2
3
4
5
6
```

The loop prints every number in the list without checking any additional conditions.

Unlike the previous example, there is no `if` or `else` statement deciding which numbers should be printed.

The loop simply goes through each element until it reaches the end of the list.

This is an example of a **loop without a conditional statement**.

## Checking for Inequalities

Imagine you have just been hired to work at **Rockstar Games**, and you have been asked to check customers' ages before allowing them to purchase **Grand Theft Auto VI**.

For this example, customers must be **18 or older** to purchase the game.

How would you approach this?

Obviously, there are many factors involved in age verification. You could probably write an entire thesis about the different aspects of the process.

However, we are only focusing on the basics here. Our goal is to keep the examples as simple as possible so we can understand the logic behind them.

One simple approach is to use **inequality comparisons**.

Let's look at the example below:

```python
age = int(input("You must be 18 or older to purchase this game. How old are you? "))

if age < 18:
    print("\nYou are under 18. You are not allowed to purchase the game.\n")
else:
    print("\nYou can now proceed with checkout.\n")
```

Output if the customer is **under 18**:

```bash
$ python3 main.py
You must be 18 or older to purchase this game. How old are you? 14

You are under 18. You are not allowed to purchase the game.
```

Output if the customer is **18 or older**:

```bash
$ python3 main.py
You must be 18 or older to purchase this game. How old are you? 33

You can now proceed with checkout.
```

In this example, we use the `<` operator to check whether the customer's age is less than 18.

If the condition is True, the customer cannot proceed.

Otherwise, the `else` statement allows the customer to continue with checkout.

## Checking for Multiple Conditions

In this week's lab, I will take things up a notch and introduce something a little different.

Instead of the usual small questions, I will include **one mini-project**.

For now, I won't spoil anything. I'll try to keep my mouth shut.

However, I strongly suggest that you understand the example below because the upcoming mini-project will be based on it, along with other concepts we have covered in previous weeks.

Let's get into it.

```python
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
```

Output:

```bash
$ python3 main.py
Please enter your age: 59
You are in the 10 to 59 age group.
```

In this example, we use `and` to check multiple conditions.

For example:

```python
age_estimate >= 10 and age_estimate < 60
```

This checks whether the age is **greater than or equal to 10 AND less than 60**.

Both conditions must be True for the corresponding message to appear.

We also use `elif` to check additional age groups if the previous conditions are False.

Now, I know this example might look a little repetitive, but remember that I am simply trying to explain the logic so you can work with more complicated examples in the future.

There are more efficient ways to organize this code, such as using a `for` loop with a list of age ranges. However, for now, I want you to focus on understanding how multiple conditions work.

> [!NOTE]
> Remember, writing clean and efficient code is an important programming habit. As your programs become larger and more complicated, organizing your code properly can make it easier to read, maintain, and improve. For now, focus on understanding the logic before worrying too much about optimization.