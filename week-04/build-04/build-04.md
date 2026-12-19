# Build 04 — Applying the loop to multiple lists

# Example 4.041

Say you were hired to create a system for a McDonald's that checks whether or not some of the additives to the burgers they sell are available. You would then need to use lists and loops as a base method to help see whether something is actually valid and is currently available at that specific branch. Here is an idea of how it's done.

```python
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
```

Output:

```bash
$ python3 main.py
Sorry, we don't have onions.
Adding lettuce.
Adding ketchup.

Your order is now complete.
```

As you can see in the example above, the system we just created had two lists: one with the available toppings, and the other with the toppings the customer requested. Then we ran a `for` loop to check if each `requested_topping` was in `available_toppings`. If it was, the system added it; otherwise, it apologized for not having the requested topping and still proceeded with the rest of the order without any problems before printing `"Your order is now complete."`

> Note: Everything in both lists is lowercase on purpose—Python string checks are case-sensitive, so `'Lettuce'` and `'lettuce'` would not count as a match.

## Removing Duplicates

Now imagine this scenario: you work in a huge corporation as a senior data engineer. You are asked to filter out duplicates in a huge list—say, a marketing email list bloated with accidental double sign-ups. Instead of hitting `ctrl+f`, reading all the lines one by one, and deleting them manually, you can use a small script that builds a cleaner version of the list with all its duplicates removed.

```python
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

print(f"\nHere is the filtered list: {cleaned_emails}")
```

Output:

```bash
$ python3 main.py
Here is the email list that needs fixing: ['alice@example.com', 'bob@example.com', 'alice@example.com', 'carol@example.com', 'bob@example.com']

Here is the filtered list: ['alice@example.com', 'bob@example.com', 'carol@example.com']
```

We can also apply methods that we learned from the past to help us filter unnecessary data. For example, if you have a list that is taking up space with empty elements that provide no useful data, you can use the `.strip()` method—which we touched upon in the past—to help remove those empty elements and keep what you find most useful.

```python
raw_tags = ["python", "  ", "", "loops", "git"]
tags = []

for tag in raw_tags:
    cleaned = tag.strip()
    if not cleaned:
        continue
    tags.append(cleaned)

print(tags)
```

Output:

```bash
$ python3 main.py
['python', 'loops', 'git']
```

