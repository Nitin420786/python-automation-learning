# ==================================================
# PYTHON CONDITIONAL STATEMENTS
# Author: Nitin Prakash
# Topics: if, elif, else, input, float, comparisons
# ==================================================

print("========== PYTHON CONDITIONAL STATEMENTS ==========")

# --------------------------------------------------
# 1. IF AND ELSE
# --------------------------------------------------

print("\n========== CPU UTILIZATION CHECK ==========")

# input() accepts user input as a string.
# float() converts the entered value to a decimal number.

try:
    cpu = float(input("Enter CPU utilization percentage: "))

    if cpu < 0 or cpu > 100:
        print("Invalid CPU utilization. Enter 0 to 100.")

    elif cpu > 50:
        print("CPU Overload")

    else:
        print("CPU Normal")

except ValueError:
    print("Invalid input. Please enter a numeric value.")


# --------------------------------------------------
# 2. IF, ELIF AND ELSE
# --------------------------------------------------

print("\n========== CPU HEALTH STATUS ==========")

try:
    cpu_usage = float(input("Enter CPU utilization percentage: "))

    if cpu_usage < 0 or cpu_usage > 100:
        print("Invalid CPU utilization. Enter 0 to 100.")

    elif cpu_usage >= 90:
        print("CRITICAL: CPU utilization is very high")

    elif cpu_usage >= 70:
        print("WARNING: CPU utilization is high")

    else:
        print("NORMAL: CPU utilization is within range")

except ValueError:
    print("Invalid input. Please enter a numeric value.")


# --------------------------------------------------
# 3. COMPARISON OPERATORS
# --------------------------------------------------

print("\n========== COMPARISON OPERATORS ==========")

server_count = 10

print("Equal to:", server_count == 10)
print("Not equal to:", server_count != 5)
print("Greater than:", server_count > 5)
print("Less than:", server_count < 20)
print("Greater than or equal:", server_count >= 10)
print("Less than or equal:", server_count <= 10)


# --------------------------------------------------
# 4. LOGICAL OPERATORS
# --------------------------------------------------

print("\n========== LOGICAL OPERATORS ==========")

cpu_usage = 75
memory_usage = 80

# AND: Both conditions must be True
if cpu_usage > 70 and memory_usage > 70:
    print("CPU and Memory utilization are high")

# OR: At least one condition must be True
if cpu_usage > 70 or memory_usage > 90:
    print("At least one resource exceeded its threshold")

# NOT: Reverses a Boolean condition
server_running = True

if not server_running:
    print("Server is stopped")
else:
    print("Server is running")


# --------------------------------------------------
# 5. NESTED IF
# --------------------------------------------------

print("\n========== NESTED IF ==========")

server_running = True
cpu_usage = 85

if server_running:
    print("Server is running")

    if cpu_usage > 80:
        print("Warning: CPU utilization is high")
    else:
        print("CPU utilization is normal")

else:
    print("Server is not running")


print("\n========== SCRIPT COMPLETED ==========")
