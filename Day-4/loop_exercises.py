# Day 4 – Five Loop Exercises

# 1. Print numbers from 1 to 10 using a for loop.
print("\nExercise 1: Numbers 1 to 10")
for number in range(1, 11):
    print(number, end=" ")
print()

# 2. Display a multiplication table.
print("\nExercise 2: Multiplication table")
table_number = int(input("Enter a number: "))
for multiplier in range(1, 11):
    print(f"{table_number} x {multiplier} = {table_number * multiplier}")

# 3. Find the sum from 1 to n.
print("\nExercise 3: Sum from 1 to n")
n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Please enter a non-negative integer.")
else:
    total = 0
    for value in range(1, n + 1):
        total += value
    print("Sum:", total)

# 4. Count the digits in a non-negative integer.
print("\nExercise 4: Digit count")
number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Please enter a non-negative integer.")
else:
    remaining = number
    digit_count = 1 if number == 0 else 0
    while remaining > 0:
        digit_count += 1
        remaining //= 10
    print("Number of digits:", digit_count)

# 5. Reverse a non-negative integer.
print("\nExercise 5: Reverse a number")
number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Please enter a non-negative integer.")
else:
    remaining = number
    reversed_number = 0
    while remaining > 0:
        digit = remaining % 10
        reversed_number = reversed_number * 10 + digit
        remaining //= 10
    print("Reversed number:", reversed_number)
