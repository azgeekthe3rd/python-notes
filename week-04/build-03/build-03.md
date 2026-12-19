# Build 03 — Empty-list checks, and filtering and updating items in a loop.


## Filtering and Updating items in a list:
Say you are a teacher marking students' exams, and you have a list of every grade achieved in the class, and you wanted to know which students passed (and how many, if you count them). How would you go about that? A simple solution would be by filtering items in a list using for-loops. Here is an example:


```python
grades = [27, 33, 15, 96, 45, 55, 87]
passed = []

for grade in grades:
    if grade >= 50:
        passed.append(grade)

print("The students who passed scored: ")
print(passed)
```

Output:

```bash
$ python3 main.py
The students who passed scored: 
[96, 55, 87]
```

Now as you can see from the example above. We successfully integrated if-statements with lists to filter out unnecessary items and help us gain a bit of understanding of our data. Now say we would like to produce a new list with certain updated data from a list using for loops, for specific objects. Say you would only like to capitalize the name `sam` inside a list. How would you even go about that. Here is a simple example of doing so. You can use the same logic from the previous example.

```python
names = ["sam", "alex", "sam"]
fixed = []

for name in names:
    if name == "sam":
        fixed.append("Sam")
    else:
        fixed.append(name)

print(fixed)
```


Output: 

```bash
$ python3 main.py
['Sam', 'alex', 'Sam']
```


## Empty list checks:

Say for instance you would like to implement what you have learned in the past examples and use an if statement to check whether or not a list is actually empty or not. You can simply do so by using an `if not` statement, this is going to check if the list even has any elements or is completely empty. I will get more into it in the future but for now please pay attention to logic because I haven't shown any like this before:

```python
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
```

Output:

```bash
$ python3 main.py
There are no cars available inside the list

Here are the groceries we have: ['apples', 'oranges', 'pineapples', 'bananas']
```


> [!NOTE]
> Note that, this shouldn't necessarily make sense at first given how the ideas in this week's lessons are constructed, however we needed to tackle this from the beginning so we don't run into bigger knowledge gaps in the future. For now try to just understand the logic behind everything.

