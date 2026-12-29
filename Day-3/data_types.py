# Day 3 – Python Built-in Data Types

student_name = "Raghu"       # str: text
year_of_study = 2            # int: whole number
practice_hours = 1.5         # float: decimal number
is_learning = True           # bool: True or False

print(student_name, "->", type(student_name).__name__)
print(year_of_study, "->", type(year_of_study).__name__)
print(practice_hours, "->", type(practice_hours).__name__)
print(is_learning, "->", type(is_learning).__name__)

# Type conversion
hours_text = str(practice_hours)
print("Converted value:", hours_text)
print("Converted type:", type(hours_text).__name__)
