# Day 4 – Five Conditional Exercises
# Run this file and provide the requested input for each exercise.

# 1. Classify a number as positive, negative or zero.
print("\nExercise 1: Number classification")
number = float(input("Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# 2. Check whether an integer is even or odd.
print("\nExercise 2: Even or odd")
number = int(input("Enter an integer: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Find the largest of three numbers.
print("\nExercise 3: Largest of three")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print("Largest:", largest)

# 4. Determine pass or fail (pass mark = 40).
print("\nExercise 4: Pass or fail")
mark = float(input("Enter mark out of 100: "))
if not 0 <= mark <= 100:
    print("Invalid mark")
elif mark >= 40:
    print("Pass")
else:
    print("Fail")

# 5. Assign a grade.
print("\nExercise 5: Grade classification")
mark = float(input("Enter mark out of 100: "))
if not 0 <= mark <= 100:
    print("Invalid mark")
elif mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
elif mark >= 60:
    print("Grade D")
elif mark >= 40:
    print("Grade E")
else:
    print("Grade F")
