name = "Priya"
age = 29
height = 5.5
is_student = False
print("Name:", name, "Age:", age, "Height:", height, "Is Student:", is_student) # task 1

print("Name:", name, "|", "Age:", age, "|", "Height:", height, "|", "Is Student:", is_student) # task 2

'''
Task 3: Arithmetic Operations Using the age variable, calculate and print:

Age in months
Age in days (assume 365 days/year)
The remainder when age is divided by 7
Age raised to the power of 2
'''
age_in_months = age * 12
age_in_days = age * 365
remainder = age % 7
age_squared = age ** 2

print("Age in months:", age_in_months)
print("Age in days:", age_in_days)
print("Remainder when age is divided by 7:", remainder)
print("Age squared:", age_squared)