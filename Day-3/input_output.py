# Day 3 – Input and Output with Basic Validation

print("Student Information")
name = input("Enter your name: ").strip()
department = input("Enter your department: ").strip()

while True:
    age_text = input("Enter your age in years: ").strip()
    try:
        age = int(age_text)
        if age < 0:
            print("Age cannot be negative. Try again.")
            continue
        break
    except ValueError:
        print("Please enter age as a whole number.")

print("\n--- Student Summary ---")
print("Name:", name if name else "Not provided")
print("Department:", department if department else "Not provided")
print("Age:", age)
print("Age next year:", age + 1)
