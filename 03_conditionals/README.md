# 🐍 Python Conditional Statements

## 📖 Introduction

Welcome to the third chapter of my Python scripting learning journey!

In this section, I am learning **conditional statements in Python** and understanding how programs make decisions based on different conditions.

Conditional statements are important in automation because they allow scripts to perform different actions depending on the current situation.

For example, in Linux and Cloud Infrastructure Management, conditional statements can help us:

- Check CPU utilization.
- Identify high memory usage.
- Verify whether services are running.
- Check disk utilization.
- Identify abnormal server conditions.
- Display warnings when thresholds are exceeded.

This module demonstrates conditional statements through practical CPU monitoring examples.

---

# 📂 1. Files in This Module

**conditionals.py**

The Python script demonstrates:

1. `if` and `else` statements.
2. `if`, `elif`, and `else` statements.
3. User input using `input()`.
4. Type conversion using `float()`.
5. Comparison operators.
6. Logical operators.
7. Nested conditional statements.
8. Basic input validation and exception handling.

**README.md**

Contains explanations, examples, expected outputs, and Linux execution commands.

---

# 📌 2. What Are Conditional Statements?

Conditional statements allow Python programs to execute different blocks of code depending on whether a condition evaluates to `True` or `False`.

### Basic syntax

`if condition:`

`    statement`

`else:`

`    statement`

### Explanation

- `if` checks whether a condition is true.
- `else` executes when the associated `if` condition is false.
- A colon (`:`) indicates the beginning of a code block.
- Indentation identifies statements belonging to that block.

Python commonly uses four spaces for indentation.

---

# 📌 3. Understanding User Input

In my handwritten notes, I learned about the `input()` function.

### Example

`cpu = input("Enter CPU utilization: ")`

This statement asks the user to enter a value.

However, there is an important concept:

**The `input()` function always returns a string.**

For example, if the user enters:

`75.5`

Python initially receives the text `"75.5"`.

It does not automatically treat the input as a floating-point number.

## Why is conversion necessary?

CPU utilization is numerical information.

To compare CPU utilization with numerical thresholds, we must convert the input into a numeric data type.

### Correct approach

`cpu = float(input("Enter CPU utilization: "))`

### How it works

1. `input()` displays a message.
2. The user enters a value.
3. Python receives the input as a string.
4. `float()` converts the string into a floating-point number.
5. The converted value is assigned to `cpu`.

For example:

User enters: `75.5`

Stored value: `75.5`

Data type: `float`

**Important:** If the user enters non-numeric text, `float()` raises a `ValueError`.

The script uses `try` and `except` to handle this situation.

---

# 📌 4. IF and ELSE Statements

**Script section:** CPU UTILIZATION CHECK

The first example demonstrates basic decision-making using CPU utilization.

### Example logic

`if cpu > 50:`

`    print("CPU Overload")`

`else:`

`    print("CPU Normal")`

### Explanation

The condition checks whether CPU utilization is greater than 50%.

If the condition is true, Python displays:

**CPU Overload**

Otherwise, Python displays:

**CPU Normal**

### Example 1

Input: `75`

Output: `CPU Overload`

### Example 2

Input: `30`

Output: `CPU Normal`

### Example 3

Input: `50`

Output: `CPU Normal`

The value 50 is considered normal because the condition uses `>` rather than `>=`.

The complete script also checks that CPU utilization is between 0 and 100.

### Learning outcome

I learned how Python uses conditions to select which block of code should execute.

---

# 📌 5. IF, ELIF and ELSE Statements

**Script section:** CPU HEALTH STATUS

Sometimes two possible outcomes are not enough.

For example, a monitoring script may need to distinguish between:

- Normal utilization
- High utilization
- Critical utilization

Python provides `elif` to evaluate additional conditions.

### Example logic

`if cpu_usage >= 90:`

`    print("CRITICAL")`

`elif cpu_usage >= 70:`

`    print("WARNING")`

`else:`

`    print("NORMAL")`

### Explanation

Python evaluates the conditions from top to bottom.

The first true condition determines which branch executes.

After executing that branch, Python skips the remaining branches in the same conditional chain.

### Example thresholds

| CPU Utilization | Status |
|---|---|
| Below 70% | NORMAL |
| 70% to below 90% | WARNING |
| 90% to 100% | CRITICAL |

These thresholds are examples used for learning.

### Example outputs

Input: `45`

Output: `NORMAL: CPU utilization is within range`

Input: `75`

Output: `WARNING: CPU utilization is high`

Input: `95`

Output: `CRITICAL: CPU utilization is very high`

### Why is condition order important?

The critical condition is checked before the warning condition.

If `cpu_usage >= 70` were checked first, a value of 95 would satisfy that condition and display WARNING rather than CRITICAL.

Therefore, when using overlapping conditions, the order of evaluation matters.

---

# 📌 6. Comparison Operators

**Script section:** COMPARISON OPERATORS

Comparison operators compare values and return Boolean results.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `10 == 10` |
| `!=` | Not equal to | `10 != 5` |
| `>` | Greater than | `10 > 5` |
| `<` | Less than | `10 < 20` |
| `>=` | Greater than or equal to | `10 >= 10` |
| `<=` | Less than or equal to | `10 <= 10` |

### Important distinction

`=` is used for assignment.

`==` is used for comparison.

For example:

`server_count = 10`

This assigns the value 10.

`server_count == 10`

This checks whether the variable equals 10.

### Expected output from the script

Equal to: True

Not equal to: True

Greater than: True

Less than: True

Greater than or equal: True

Less than or equal: True

---

# 📌 7. Logical Operators

**Script section:** LOGICAL OPERATORS

Logical operators combine or reverse conditions.

Python provides three main logical operators:

- `and`
- `or`
- `not`

## AND operator

Both conditions must be true.

Example:

`if cpu_usage > 70 and memory_usage > 70:`

`    print("CPU and Memory utilization are high")`

If CPU utilization is 75 and memory utilization is 80, both conditions are true.

**Output:**

CPU and Memory utilization are high

## OR operator

At least one condition must be true.

Example:

`if cpu_usage > 70 or memory_usage > 90:`

`    print("At least one resource exceeded its threshold")`

The condition is true if either CPU or memory exceeds its respective threshold.

## NOT operator

The `not` operator reverses the truth value of a condition.

Example:

`server_running = True`

`if not server_running:`

`    print("Server is stopped")`

`else:`

`    print("Server is running")`

**Output:**

Server is running

### Practical application

Logical operators help combine multiple infrastructure health checks.

For example, a script could evaluate CPU utilization and memory utilization together before displaying an alert.

---

# 📌 8. Nested IF Statements

**Script section:** NESTED IF

A nested conditional is an `if` statement written inside another conditional block.

### Example

`server_running = True`

`cpu_usage = 85`

`if server_running:`

`    print("Server is running")`

`    if cpu_usage > 80:`

`        print("Warning: CPU utilization is high")`

### Explanation

First, Python checks whether the server is running.

If the condition is true, it evaluates the CPU utilization.

This allows the script to make a second decision based on the result of the first condition.

### Expected output

Server is running

Warning: CPU utilization is high

### Practical application

Nested conditions can be useful when:

1. Checking whether a server is reachable.
2. Checking CPU utilization only when the server is available.
3. Displaying a warning when CPU utilization exceeds a threshold.

---

# 📌 9. Input Validation and Exception Handling

The script also includes basic input validation.

This is important because users may enter unexpected values.

### Invalid numerical input

CPU utilization percentages should normally fall between 0 and 100.

For example:

Input: `150`

Output:

Invalid CPU utilization. Enter 0 to 100.

### Invalid text input

If the user enters:

`abc`

Python cannot convert it into a floating-point number.

The script handles this using:

`try:`

`    cpu = float(input("Enter CPU utilization: "))`

`except ValueError:`

`    print("Invalid input. Please enter a numeric value.")`

### Why is this useful?

Input validation helps prevent scripts from failing unexpectedly when users enter incorrect values.

**Note:** This is a basic introduction to exception handling. More detailed exception-handling concepts will be covered in a future module.

---

# 🖥️ 10. Creating and Executing the Script in Linux

I am practicing Python scripting directly from the Linux terminal using the `vi` editor.

## Step 1: Check Python version

`python3 --version`

## Step 2: Create the Python file

`vi conditionals.py`

## Step 3: Enter Insert Mode

Press `i`.

## Step 4: Write the Python script

Enter the code from `conditionals.py`.

## Step 5: Save and exit

1. Press `Esc`.
2. Type `:wq`.
3. Press Enter.

## Step 6: Execute the script

`python3 conditionals.py`

## Step 7: Enter CPU utilization

The script asks for CPU utilization twice:

- First, to demonstrate `if` and `else`.
- Second, to demonstrate `if`, `elif`, and `else`.

Enter a numerical value when prompted.

The remaining sections run automatically.

## Step 8: Verify the output

Compare the displayed results with the examples in this README.

### Useful Linux commands

| Command | Purpose |
|---|---|
| `pwd` | Show current directory |
| `ls -l` | List files |
| `vi conditionals.py` | Create or edit script |
| `cat conditionals.py` | Display script contents |
| `python3 --version` | Check Python version |
| `python3 conditionals.py` | Execute script |

---

# ☁️ 11. Relevance to Cloud and Infrastructure Automation

Conditional statements are essential for writing automation scripts.

| Concept | Potential Infrastructure Use |
|---|---|
| `if` | Check whether CPU exceeds a threshold |
| `else` | Handle normal operating conditions |
| `elif` | Classify warning and critical conditions |
| `and` | Check CPU and memory together |
| `or` | Detect when either resource exceeds a threshold |
| `not` | Check whether a service is not running |
| Nested `if` | Perform additional checks when a server is available |
| `try/except` | Handle invalid input and conversion errors |

These concepts can eventually be combined with libraries such as `psutil` to collect actual server metrics.

---

# 🎯 12. What I Learned

Through this module, I practiced:

- Understanding conditional statements.
- Using `if`, `elif`, and `else`.
- Accepting user input using `input()`.
- Converting strings into floating-point numbers.
- Comparing values using comparison operators.
- Combining conditions using logical operators.
- Writing nested conditional statements.
- Validating CPU utilization inputs.
- Handling invalid numerical input.
- Creating and executing Python scripts in Linux
