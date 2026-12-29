
# Task 2: Python Type Conversion

# 1. String to integer
try:
    age = int("25")
    print("Age:", age)
    print("Data type:", type(age))

except ValueError as error:
    print("Invalid integer conversion:", error)


# 2. String to float
try:
    salary = float("45000.75")
    print("Salary:", salary)
    print("Data type:", type(salary))

except ValueError as error:
    print("Invalid float conversion:", error)


# 3. Integer to string
try:
    employee_id = 101
    employee_id = str(employee_id)

    print("Employee ID:", employee_id)
    print("Data type:", type(employee_id))

except (TypeError, ValueError) as error:
    print("String conversion failed:", error)


# 4. Invalid integer conversion
try:
    number = int("Python")
    print(number)

except ValueError as error:
    print("Cannot convert text to integer:", error)


# 5. Invalid float conversion
try:
    amount = float("Ten Thousand")
    print(amount)

except ValueError as error:
    print("Cannot convert text to float:", error)


# 6. User input conversion
try:
    monthly_salary = float(input("Enter monthly salary: "))

    if monthly_salary < 0:
        raise ValueError("Salary cannot be negative.")

    annual_salary = monthly_salary * 12

    print("Monthly salary:", monthly_salary)
    print("Annual salary:", annual_salary)

except ValueError as error:
    print("Invalid salary:", error)

finally:
    print("Type conversion task completed.")
