# Python Variables, Constants, Data Types and Data Structures

## Objective

This section documents my learning of Python variables,
constants, data types and data structures using Linux.

I am practicing how to create Python files with the vi editor,
write Python code, execute scripts and understand their output.

## 1. Variables

A variable is a name that refers to a value in Python.

Example:

    name = "Nitin"
    age = 25

    print(name)
    print(age)

Expected output:

    Nitin
    25

Important points:
- Variables are created using the assignment operator (=).
- Variable names are case-sensitive.
- Strings must be enclosed in quotes.
- To print a variable's value, do not put its name in quotes.

For example:

    print("name")  # Prints the text name
    print(name)    # Prints Nitin

### Linux commands

Create the file:

    vi variables.py

Press i to enter Insert Mode.
Write the Python code.
Press Esc, type :wq and press Enter to save.

Execute:

    python3 variables.py

## 2. Constants

A constant represents a value that should not change
during program execution.

Python does not enforce constants, but programmers use
UPPERCASE variable names to indicate that a value
should remain unchanged.

Example:

    PI = 3.14159
    MAX_RETRIES = 3

    print(PI)
    print(MAX_RETRIES)

Expected output:

    3.14159
    3

### Linux commands

    vi constants.py
    python3 constants.py

## 3. Python Data Types

Data types describe the kind of value stored in a variable.

### Integer (int)

Stores whole numbers.

    server_count = 10

    print(server_count)
    print(type(server_count))

Output:

    10
    <class 'int'>

### Float (float)

Stores floating-point numbers.

    cpu_usage = 75.5

    print(cpu_usage)
    print(type(cpu_usage))

Output:

    75.5
    <class 'float'>

### String (str)

Stores text enclosed in single or double quotes.

    server_name = "LinuxServer01"

    print(server_name)
    print(type(server_name))

Output:

    LinuxServer01
    <class 'str'>

### Boolean (bool)

Stores either True or False.

    server_running = True

    print(server_running)
    print(type(server_running))

Output:

    True
    <class 'bool'>

Note: Python uses True and False with capital first letters.

### Linux commands

    vi datatypes.py
    python3 datatypes.py

## 4. Python Data Structures

Data structures help organize and manage collections
of information.

The four basic Python collection types are:

1. List
2. Dictionary
3. Tuple
4. Set

## 4.1 Lists

A list stores multiple values in one variable.

Lists:
- Use square brackets []
- Preserve insertion order
- Allow duplicate values
- Are mutable (can be modified)
- Support indexing starting from 0

Example:

    environments = ["dev", "test", "prod"]

    print(environments)
    print(environments[0])
    print(environments[2])

Output:

    ['dev', 'test', 'prod']
    dev
    prod

### Adding an item

    environments.append("uat")
    print(environments)

Output:

    ['dev', 'test', 'prod', 'uat']

### Modifying an item

    environments[1] = "qa"
    print(environments)

Output:

    ['dev', 'qa', 'prod', 'uat']

### Linux commands

    vi lists.py
    python3 lists.py

## 4.2 Dictionaries

A dictionary stores information using key-value pairs.

Dictionaries:
- Use curly brackets {}
- Store data as key: value
- Require unique keys
- Are mutable
- Preserve insertion order in modern Python

Example:

    info = {
        "name": "Nitin",
        "experience": 2.5,
        "environments": ["dev", "test", "prod"]
    }

    print(info["name"])
    print(info["experience"])
    print(info["environments"])

Output:

    Nitin
    2.5
    ['dev', 'test', 'prod']

### Accessing a specific value

    print(info["environments"][0])

Output:

    dev

Explanation:

- info["environments"] accesses the list.
- [0] accesses its first element.

### Adding a new key

    info["role"] = "Cloud Engineer"

    print(info["role"])

Output:

    Cloud Engineer

### Linux commands

    vi dictionaries.py
    python3 dictionaries.py

## 4.3 Tuples

A tuple stores multiple values in one variable.

Tuples:
- Use parentheses ()
- Preserve order
- Allow duplicate values
- Are immutable (cannot be modified after creation)
- Support indexing starting from 0

Example:

    days_of_week = ("Mon", "Tue", "Wed", "Thu")

    print(days_of_week)
    print(days_of_week[2])

Output:

    ('Mon', 'Tue', 'Wed', 'Thu')
    Wed

### Important difference

A list can be modified:

    numbers = [10, 20, 30]
    numbers[0] = 100

A tuple cannot be modified through item assignment:

    numbers = (10, 20, 30)
    numbers[0] = 100

The tuple example raises TypeError.

### Linux commands

    vi tuples.py
    python3 tuples.py

## 4.4 Sets

A set stores unique elements.

Sets:
- Use curly brackets {} for non-empty sets
- Do not allow duplicate elements
- Do not support indexing
- Are mutable
- Do not guarantee element order

Example:

    numbers = {0, 1, 2, 1, 6, 4, 3, 4, 6, 2}

    print(numbers)

The result contains only unique values:

    {0, 1, 2, 3, 4, 6}

The display order may differ.

### Adding an element

    numbers.add(10)
    print(numbers)

The set now also contains 10.

### Removing an element

    numbers.remove(2)
    print(numbers)

The set no longer contains 2.

### Important

An empty set is created using:

    empty_set = set()

Using {} creates an empty dictionary, not a set.

### Linux commands

    vi sets.py
    python3 sets.py

## 5. Comparison of Python Collections

| Feature | List | Tuple | Set | Dictionary |
|---------|------|-------|-----|------------|
| Syntax | [] | () | {} | {key: value} |
| Ordered | Yes | Yes | No | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Yes | Yes | No | Keys must be unique |
| Indexing | Yes | Yes | No | Access by key |

## 6. Useful Linux Commands

Check Python version:

    python3 --version

Check the current directory:

    pwd

List files:

    ls -l

Create a Python script:

    vi filename.py

Run a Python script:

    python3 filename.py

Display file contents:

    cat filename.py

## 7. What I Learned

- How variables store values in Python
- How constants are represented by naming conventions
- Differences between int, float, str and bool
- How to use lists to store multiple values
- How to access dictionary values using keys
- Why tuples are immutable
- How sets eliminate duplicate values
- How to create and execute Python scripts in Linux
