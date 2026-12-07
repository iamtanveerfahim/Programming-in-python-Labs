# Lab 06 - Problem 2: Arithmetic on two user numbers with ValueError and ZeroDivisionError handling
# Topics: try, except (multiple), else, finally, input validation

try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    operator = input("Choose an operation (+, -, *, /): ").strip()

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        result = a / b
    else:
        raise ValueError(f"'{operator}' is not one of +, -, *, /")
except ValueError as error:
    print("Invalid input:", error)
except ZeroDivisionError:
    print("Cannot divide by zero. Please enter a non-zero second number.")
else:
    print(f"Result: {a} {operator} {b} = {result}")
finally:
    print("Calculation finished.")
