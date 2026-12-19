# Week 4 — Lab

> Everything here uses only what was covered in builds 01 to 04.

---

## How this works

1. Open `starter.py`. Fill in each task.
2. Run it and check your output against the expected output below.
3. Only look at `solution.py` once you have tried properly.

```bash
python starter.py
```

---

## Task 1 — Looping with a conditional

You are given the list `['cat', 'duck', 'elephant', 'dog', 'hamster']`. Loop through the list: if the item is `'duck'`, print it in uppercase using `.upper()`. Otherwise, print it in title case using `.title()`.

**Expected output**

```
Cat
DUCK
Elephant
Dog
Hamster
```

---

## Task 2 — `if`, `elif`, and `else`

Ask the user to enter a temperature as an integer. Use `if`, `elif`, and `else` to print `"Freezing"` if the temperature is `0` or below, `"Chilly"` if it is below `15`, and `"Warm"` otherwise.

**Expected output** *(example input: `5`)*

```
Enter the temperature: 5
Chilly
```

---

## Task 3 — Filtering items in a loop

You are given the list of grades `[27, 33, 15, 96, 45, 55, 87]` and an empty list called `passed`. Loop through `grades` and append any grade that is `50` or above to `passed`. Then print a heading followed by the `passed` list.

**Expected output**

```
The students who passed scored:
[96, 55, 87]
```

---

## Task 4 — Empty-list checks

You are given two lists: `groceries = ['apples', 'oranges', 'pineapples', 'bananas']` and `cars = []`. Use `if not` to check whether each list is empty and print an appropriate message for both.

**Expected output**

```
There are no cars available inside the list.
Here are the groceries we have: ['apples', 'oranges', 'pineapples', 'bananas']
```

---

## Task 5 — Multiple lists & removing duplicates

You are given two lists:
- `available_toppings = ['Cheese', 'letus', 'tomatoes', 'mayonase', 'ketchup', 'mustard', 'Extra patty']`
- `requested_toppings = ['onions', 'letus', 'ketchup']`

Loop through `requested_toppings` and check whether each one is in `available_toppings`. Print `"Adding <topping>."` if it is available, or `"Sorry, we don't have <topping>."` if it is not. Finish by printing `"Your order is now complete."` on a new line.

Then, given `emails = ['alice@example.com', 'bob@example.com', 'alice@example.com', 'carol@example.com', 'bob@example.com']`, create a new list `cleaned_emails` containing no duplicates, and print it with a label.

**Expected output**

```
Sorry, we don't have onions.
Adding letus.
Adding ketchup.

Your order is now complete.

Cleaned emails: ['alice@example.com', 'bob@example.com', 'carol@example.com']
```

---

<div align="center">

**Back to:** [Week 4](../)

</div>