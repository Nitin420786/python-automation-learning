# 🐍 Python Fundamentals: Variables, Constants, Data Types & Data Structures

## 📖 Introduction

Welcome to the second chapter of my Python scripting learning journey!

This section documents my understanding of Python variables, constants, data types, and data structures.

I am learning Python using the Linux terminal and practicing how to create, edit, save, and execute Python scripts using the `vi` editor.

My goal is to build a strong foundation in Python programming and gradually apply these concepts to Linux administration, Cloud Infrastructure Management, and automation.

This repository includes both **theoretical explanations and practical Python scripts**, allowing readers to understand the concepts and execute the examples themselves.

---

# 📂 1. Repository Structure

This section contains three Python scripts and one README file.

- ***A potentially unsafe link has been removed***: Variables, assigning values, printing variables, checking types, and updating values.
- ***A potentially unsafe link has been removed***: Constants, uppercase naming conventions, and checking their types.
- ***A potentially unsafe link has been removed***: Python data types and the four main collection types.
- **README.md**: Documentation explaining the concepts, examples, commands, and expected outputs.

### How to run the scripts

Make sure Python 3 is installed.

Check the installed version:

`python3 --version`

Navigate to the directory containing the scripts.

Run each script:

- `python3 variables.py`
- `python3 constants.py`
- `python3 data_types_and_structures.py`

Each script displays headings to separate the different concepts.

---

# 📌 2. Python Variables

**Script:** *A potentially unsafe link has been removed*

## What is a variable?

A variable is a name that refers to a value in Python.

Variables allow us to store information and reuse it throughout a program.

For example, instead of repeatedly writing a person's name, we can assign it to a variable and reference that variable whenever required.

### Example

`name = "Nitin"`

`age = 25`

Here:

- `name` is a variable containing the string `"Nitin"`.
- `age` is a variable containing the integer `25`.
- `=` is the assignment operator.

### Printing variables

`print("Name:", name)`

`print("Age:", age)`

**Expected output:**

Name: Nitin

Age: 25

## Difference between strings and variables

This was one of the first important concepts I learned.

Consider:

`print("name")`

**Output:** name

Now consider:

`print(name)`

**Output:** Nitin

### Why are the outputs different?

When a value is enclosed in quotation marks, Python interprets it as a string.

Without quotation marks, Python treats `name` as a variable reference and retrieves its stored value.

**Important:** Python variable names are case-sensitive.

For example, `name` and `Name` are different identifiers.

## Updating variable values

Variables can be reassigned during program execution.

Example:

`age = 25`

`age = 26`

`print(age)`

**Output:** 26

The second assignment changes the value associated with `age`.

## Checking a variable's data type

Python provides the built-in `type()` function.

Example:

`print(type(name))`

`print(type(age))`

**Expected output:**

- `<class 'str'>`
- `<class 'int'>`

## Important rules for naming variables

- Variable names can contain letters, numbers, and underscores.
- Variable names cannot begin with a number.
- Spaces are not allowed in variable names.
- Python keywords cannot be used as variable names.
- Variable names are case-sensitive.
- Descriptive names improve code readability.

**Recommended:** `server_count`, `cpu_usage`, `server_name`

**Avoid:** `1server`, `server name`

## Practical application in Cloud Infrastructure

Variables can store:

- Server names
- CPU utilization
- Memory usage
- Environment names
- Server counts
- Application status

For example, a monitoring script could store a server name in `server_name` and its CPU utilization in `cpu_usage`.

### Linux execution

Create or edit the script:

`vi variables.py`

Execute:

`python3 variables.py`

---

# 📌 3. Python Constants

**Script:** *A potentially unsafe link has been removed*

## What is a constant?

A constant represents a value that is intended to remain unchanged throughout a program.

Unlike some other programming languages, Python does not enforce constants for ordinary variables.

Instead, Python programmers follow the convention of writing constant names in uppercase letters.

### Example

`PI = 3.14159`

`MAX_RETRIES = 3`

Here:

- `PI` represents a mathematical constant.
- `MAX_RETRIES` represents the maximum number of retry attempts allowed by an application.

## Why use constants?

Constants help make code:

- Easier to read
- Easier to maintain
- More consistent
- Less dependent on repeated hard-coded values

For example, a cloud automation script may use `MAX_RETRIES` to define the intended maximum number of retries when an operation fails.

## Printing constants

`print("PI:", PI)`

`print("Maximum Retries:", MAX_RETRIES)`

**Expected output:**

PI: 3.14159

Maximum Retries: 3

## Checking constant data types

`print(type(PI))`

`print(type(MAX_RETRIES))`

**Expected output:**

- `<class 'float'>`
- `<class 'int'>`

### Important learning

Python does not prevent reassignment simply because a variable name is uppercase.

For example, `MAX_RETRIES = 5` is valid Python syntax.

However, changing a constant's intended value may cause unexpected application behavior.

Therefore, uppercase constants should normally remain unchanged after initialization.

### Linux execution

`vi constants.py`

`python3 constants.py`

---

# 📌 4. Python Data Types

**Script:** *A potentially unsafe link has been removed*

## What are data types?

Data types describe the kind of value being used in a Python program.

Understanding data types is important because different types support different operations.

For example:

- Whole numbers can represent server counts.
- Decimal numbers can represent CPU utilization.
- Strings can represent server names.
- Boolean values can represent operational status.

The four basic data types covered in this section are:

| Data Type | Python Type | Example | Practical Use |
|---|---|---|---|
| Integer | `int` | `10` | Number of servers |
| Float | `float` | `75.5` | CPU utilization |
| String | `str` | `"LinuxServer01"` | Server hostname |
| Boolean | `bool` | `True` | Server running status |

## 4.1 Integer

An integer represents a whole number without a fractional component.

**Script example:**

`server_count = 10`

`print(server_count)`

`print(type(server_count))`

**Expected output:**

10

`<class 'int'>`

### Practical use

Integers are useful for storing:

- Number of running servers
- Number of failed jobs
- Number of active connections
- Retry counts

## 4.2 Float

A float represents a floating-point number.

**Script example:**

`cpu_usage = 75.5`

`print(cpu_usage)`

`print(type(cpu_usage))`

**Expected output:**

75.5

`<class 'float'>`

### Practical use

Floats are useful for:

- CPU utilization percentages
- Memory utilization
- Response times
- Disk usage measurements

**Note:** Floating-point calculations may introduce small rounding differences because many decimal fractions cannot be represented exactly in binary.

## 4.3 String

A string represents text.

Strings can be enclosed in single or double quotation marks.

**Script example:**

`server_name = "LinuxServer01"`

`print(server_name)`

`print(type(server_name))`

**Expected output:**

LinuxServer01

`<class 'str'>`

### Practical use

Strings are commonly used for:

- Server hostnames
- Application names
- Environment names
- Log messages
- File paths

## 4.4 Boolean

A Boolean represents one of two values:

- `True`
- `False`

**Script example:**

`server_running = True`

`print(server_running)`

`print(type(server_running))`

**Expected output:**

True

`<class 'bool'>`

### Practical use

Boolean values are useful for checking conditions such as:

- Whether a service is running
- Whether a backup completed
- Whether a server is reachable
- Whether a configuration check passed

**Important:** Python uses `True` and `False`, not lowercase `true` and `false`.

---

# 📌 5. Python Data Structures

## What are data structures?

Data structures organize and store collections of values.

During my initial Python practice, I learned that a single variable can refer to a collection containing multiple values.

Python provides several built-in collection types.

The four main types covered here are:

1. List
2. Dictionary
3. Tuple
4. Set

Each has different characteristics and is useful in different situations.

---

# 📌 6. Python Lists

**Script:** *A potentially unsafe link has been removed*

## What is a list?

A list stores multiple values in a single variable.

Lists are created using square brackets `[]`.

### Important characteristics

- Lists preserve insertion order.
- Lists are mutable.
- Lists allow duplicate values.
- Lists can contain different data types.
- List indexing starts from zero.

### Example

`environments = ["dev", "test", "prod"]`

This list contains three environment names.

## Accessing list elements

`print(environments[0])`

**Output:** dev

`print(environments[2])`

**Output:** prod

### Understanding indexing

| Index | Value |
|---|---|
| 0 | dev |
| 1 | test |
| 2 | prod |

Python uses zero-based indexing.

Therefore, the first element is accessed using index `0`.

## Adding elements

The `append()` method adds an element to the end of a list.

**Example:**

`environments.append("uat")`

**Result:**

`['dev', 'test', 'prod', 'uat']`

## Modifying elements

Lists are mutable, meaning their elements can be changed.

**Example:**

`environments[1] = "qa"`

**Result:**

`['dev', 'qa', 'prod', 'uat']`

## Practical application

Lists are useful when managing multiple cloud environments.

For example:

`["dev", "test", "prod"]`

A future automation script could iterate through this list and perform checks for each environment.

---

# 📌 7. Python Dictionaries

## What is a dictionary?

A dictionary stores information as key-value pairs.

Dictionaries use curly brackets `{}`.

Each key identifies a corresponding value.

### Example

The dictionary in my script contains:

- `name`: Nitin
- `experience`: 2.5
- `environments`: dev, test, prod

**Python example:**

`info = {"name": "Nitin", "experience": 2.5, "environments": ["dev", "test", "prod"]}`

## Understanding keys and values

| Key | Value | Data Type |
|---|---|---|
| name | Nitin | String |
| experience | 2.5 | Float |
| environments | dev, test, prod | List |

This demonstrates an important concept:

**A dictionary can contain values of different data types, including other collections.**

## Accessing dictionary values

`print(info["name"])`

**Output:** Nitin

`print(info["experience"])`

**Output:** 2.5

## Accessing a list inside a dictionary

`print(info["environments"][0])`

**Output:** dev

### Explanation

First, Python accesses the value associated with the key `environments`.

That value is a list.

Next, `[0]` retrieves the first element of that list.

This is an example of accessing a nested data structure.

## Adding dictionary entries

`info["role"] = "Cloud Engineer"`

This adds a new key-value pair to the dictionary.

## Important characteristics

- Dictionaries store key-value pairs.
- Dictionary keys must be unique.
- Dictionary values can contain different data types.
- Dictionaries are mutable.
- Dictionaries preserve insertion order in Python 3.7 and later.

## Practical application

Dictionaries are useful for representing server information.

For example, an automation script could store:

- Server name
- IP address
- Environment
- Operating system
- Application status

This makes dictionaries especially useful when working with structured configuration data or cloud API responses.

---

# 📌 8. Python Tuples

## What is a tuple?

A tuple stores multiple values in one variable.

Tuples are commonly written using parentheses `()`.

### Example

`days_of_week = ("Mon", "Tue", "Wed", "Thu")`

## Important characteristics

- Tuples preserve order.
- Tuples allow duplicate values.
- Tuples support indexing.
- Tuples are immutable.

## Accessing tuple elements

`print(days_of_week[0])`

**Output:** Mon

`print(days_of_week[2])`

**Output:** Wed

## Understanding immutability

Unlike lists, tuples do not allow elements to be reassigned.

For example:

`days_of_week[0] = "Sunday"`

This raises a `TypeError`.

### Why use tuples?

Tuples are useful when the structure of a collection should remain unchanged.

Examples include:

- Fixed coordinate values
- Fixed configuration pairs
- Records whose element positions should remain consistent

**Important:** A tuple itself is immutable, but mutable objects stored inside it may still be modified.

---

# 📌 9. Python Sets

## What is a set?

A set is a collection of unique elements.

Sets are commonly created using curly brackets `{}`.

Unlike dictionaries, sets contain elements rather than key-value pairs.

### Example

`numbers = {0, 1, 2, 1, 6, 4, 3, 4, 6, 2}`

This set contains repeated values in its definition.

However, Python automatically removes duplicates.

### Unique values

The resulting set contains:

0, 1, 2, 3, 4, 6

**Important:** The display order is not guaranteed.

## Adding elements

`numbers.add(10)`

This adds `10` to the set.

## Removing elements

`numbers.remove(2)`

This removes `2` from the set.

## Important characteristics

- Sets store unique elements.
- Sets are mutable.
- Sets do not guarantee element order.
- Sets do not support indexing.
- Set elements must be hashable.
- Duplicate elements are removed automatically.

## Creating an empty set

Use:

`empty_set = set()`

Do not use `{}` to create an empty set because that creates an empty dictionary.

## Practical application

Sets are useful for removing duplicate values.

For example, if an automation script collects repeated server names or environment identifiers, a set can help identify unique entries.

---

# 📌 10. Comparison of Python Data Structures

| Feature | List | Dictionary | Tuple | Set |
|---|---|---|---|---|
| Syntax | `[]` | `{key: value}` | `()` | `{}` |
| Ordered | Yes | Yes | Yes | No guaranteed order |
| Mutable | Yes | Yes | No | Yes |
| Duplicates | Allowed | Keys unique | Allowed | Not allowed |
| Access method | Index | Key | Index | Membership |
| Common use | Collections | Structured records | Fixed collections | Unique values |

### How to choose the correct data structure

**Use a list when:**
- You need an ordered collection.
- You need to add, remove, or modify elements.
- Duplicate values are acceptable.

**Use a dictionary when:**
- You need to associate keys with values.
- You want to organize related information.
- You need to retrieve values using meaningful keys.

**Use a tuple when:**
- You need an ordered collection.
- You do not want to reassign individual elements.
- The collection's structure should remain fixed.

**Use a set when:**
- You need unique elements.
- You want to eliminate duplicates.
- You need efficient membership checks.

---

# 🖥️ 11. Creating and Executing Python Scripts in Linux

All scripts in this section can be created and executed using the Linux terminal.

## Step 1: Check the Python version

`python3 --version`

This displays the installed Python 3 version.

## Step 2: Create a Python file

For example:

`vi variables.py`

This opens the `vi` text editor.

## Step 3: Enter Insert Mode

Press `i` to start writing code.

## Step 4: Write the Python code

Enter the required Python statements.

## Step 5: Save the file

1. Press `Esc`.
2. Type `:wq`.
3. Press Enter.

The file is saved, and the editor closes.

## Step 6: Execute the script

`python3 variables.py`

The same process can be used for the other scripts.

### Commands for all three scripts

| Script | Execution Command |
|---|---|
| Variables | `python3 variables.py` |
| Constants | `python3 constants.py` |
| Data Types and Structures | `python3 data_types_and_structures.py` |

### Other useful Linux commands

| Command | Purpose |
|---|---|
| `pwd` | Display current directory |
| `ls -l` | List files with details |
| `cat variables.py` | Display script contents |
| `vi variables.py` | Open script in vi |
| `python3 --version` | Check Python version |
| `python3 variables.py` | Execute the script |

**Note:** Run these commands from the directory containing the Python files, or provide the appropriate file path.

---

# 🔍 12. Understanding the Script Outputs

Each Python script prints headings to make its output easier to read.

### variables.py

Demonstrates:

1. Creating variables.
2. Printing variable values.
3. Checking variable types.
4. Updating variables.
5. Understanding the difference between strings and variable references.

### constants.py

Demonstrates:

1. Declaring values using uppercase names.
2. Printing constant values.
3. Checking their data types.
4. Understanding Python's constant naming convention.

### data_types_and_structures.py

Demonstrates:

1. Integer, float, string, and Boolean values.
2. Checking data types using `type()`.
3. Accessing and modifying lists.
4. Accessing dictionary values using keys.
5. Accessing nested lists inside dictionaries.
6. Accessing tuple elements.
7. Understanding tuple immutability.
8. Removing duplicate values using sets.
9. Adding and removing set elements.

---

# ☁️ 13. Relevance to Cloud and Infrastructure Automation

Although these examples are beginner-friendly, the concepts form the foundation of more advanced automation.

| Python Concept | Potential Infrastructure Use |
|---|---|
| Variables | Store server names and configuration values |
| Constants | Define retry limits and thresholds |
| Integer | Count running servers |
| Float | Represent CPU and memory utilization |
| String | Store hostnames and application names |
| Boolean | Represent service status |
| List | Manage multiple servers or environments |
| Dictionary | Store server configuration information |
| Tuple | Represent fixed collections of values |
| Set | Remove duplicate server or environment identifiers |

As my Python knowledge improves, I plan to combine these concepts with Linux administration and cloud automation tasks.

---

# 🎯 14. Key Learning Outcomes

After completing these exercises, I have practiced:

- Creating and updating Python variables.
- Understanding the difference between variables and strings.
- Following constant naming conventions.
- Identifying basic Python data types.
- Using `type()` to inspect values.
- Creating and modifying lists.
- Working with dictionary keys and values.
- Accessing nested collections.
- Understanding tuple immutability.
- Using sets to remove duplicates.
- Creating Python files using the `vi` editor.
- Executing scripts using Python 3.
