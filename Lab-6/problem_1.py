# Lab 06 - Problem 1: Divide a number by zero and handle ZeroDivisionError
# Topics: try, except, else, finally

numerator = 10
denominator = 0

try:
    result = numerator / denominator
except ZeroDivisionError:
    print(f"Cannot divide {numerator} by zero.")
else:
    # Runs only when no exception happened.
    print(f"{numerator} / {denominator} = {result}")
finally:
    # Always runs, with or without an exception.
    print("Program ended.")
