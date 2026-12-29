
# Task 1: Python Exception Handling

# 1. ValueError
try:
    age = int("twenty")
except ValueError as error:
    print("ValueError:", error)


# 2. TypeError
try:
    result = "100" + 50
except TypeError as error:
    print("TypeError:", error)


# 3. ZeroDivisionError
try:
    result = 100 / 0
except ZeroDivisionError as error:
    print("ZeroDivisionError:", error)


# 4. IndexError
try:
    employees = ["Venu", "Rahul", "Priya"]
    print(employees[5])
except IndexError as error:
    print("IndexError:", error)


# 5. KeyError
try:
    employee = {"name": "Venu", "age": 25}
    print(employee["salary"])
except KeyError as error:
    print("KeyError:", error)


# 6. AttributeError
try:
    name = "Venu"
    name.append(" Kumar")
except AttributeError as error:
    print("AttributeError:", error)


# 7. Multiple exceptions
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result:", result)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Number cannot be zero.")

else:
    print("Operation completed successfully.")

finally:
    print("Exception handling execution completed.")
