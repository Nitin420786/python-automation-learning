# ==================================================
# PYTHON DATA TYPES AND DATA STRUCTURES
# Author: Nitin Prakash
# ==================================================

print("========== PYTHON DATA TYPES ==========")


# --------------------------------------------------
# 1. INTEGER
# --------------------------------------------------

server_count = 10

print("\n========== INTEGER ==========")
print("Value:", server_count)
print("Data Type:", type(server_count))


# --------------------------------------------------
# 2. FLOAT
# --------------------------------------------------

cpu_usage = 75.5

print("\n========== FLOAT ==========")
print("Value:", cpu_usage)
print("Data Type:", type(cpu_usage))


# --------------------------------------------------
# 3. STRING
# --------------------------------------------------

server_name = "LinuxServer01"

print("\n========== STRING ==========")
print("Value:", server_name)
print("Data Type:", type(server_name))


# --------------------------------------------------
# 4. BOOLEAN
# --------------------------------------------------

server_running = True

print("\n========== BOOLEAN ==========")
print("Value:", server_running)
print("Data Type:", type(server_running))


# ==================================================
# PYTHON DATA STRUCTURES
# ==================================================

print("\n========== PYTHON DATA STRUCTURES ==========")


# --------------------------------------------------
# 5. LIST
# --------------------------------------------------

print("\n========== LIST ==========")

# Lists use square brackets []
# Lists are ordered and mutable
# Lists allow duplicate values

environments = ["dev", "test", "prod"]

print("Environment List:", environments)

# Accessing elements
print("First Environment:", environments[0])
print("Third Environment:", environments[2])

# Adding an element
environments.append("uat")

print("After Adding UAT:", environments)

# Modifying an element
environments[1] = "qa"

print("After Modification:", environments)


# --------------------------------------------------
# 6. DICTIONARY
# --------------------------------------------------

print("\n========== DICTIONARY ==========")

# Dictionary stores key-value pairs
# Uses curly brackets {}

info = {
    "name": "Nitin",
    "experience": 2.5,
    "environments": ["dev", "test", "prod"]
}

print("Complete Dictionary:", info)

# Accessing dictionary values
print("Name:", info["name"])
print("Experience:", info["experience"])
print("Environments:", info["environments"])

# Accessing list inside dictionary
print("First Environment:", info["environments"][0])

# Adding a new key-value pair
info["role"] = "Cloud Engineer"

print("Updated Dictionary:", info)


# --------------------------------------------------
# 7. TUPLE
# --------------------------------------------------

print("\n========== TUPLE ==========")

# Tuple uses parentheses ()
# Tuple is ordered and immutable

days_of_week = ("Mon", "Tue", "Wed", "Thu")

print("Days:", days_of_week)

# Accessing tuple elements
print("First Day:", days_of_week[0])
print("Third Day:", days_of_week[2])

# Tuples cannot be modified using item assignment
# days_of_week[0] = "Sunday"  # TypeError


# --------------------------------------------------
# 8. SET
# --------------------------------------------------

print("\n========== SET ==========")

# Sets use curly brackets {}
# Sets store unique elements
# Sets do not guarantee element order

numbers = {0, 1, 2, 1, 6, 4, 3, 4, 6, 2}

print("Unique Numbers:", numbers)

# Adding an element
numbers.add(10)

print("After Adding 10:", numbers)

# Removing an element
numbers.remove(2)

print("After Removing 2:", numbers)


# --------------------------------------------------
# FINAL SUMMARY
# --------------------------------------------------

print("\n========== SUMMARY ==========")

print("Integer: Whole numbers")
print("Float: Decimal numbers")
print("String: Text")
print("Boolean: True or False")
print("List: Ordered and mutable")
print("Dictionary: Key-value pairs")
print("Tuple: Ordered and immutable")
print("Set: Unique elements")

print("\n========== SCRIPT COMPLETED ==========")
