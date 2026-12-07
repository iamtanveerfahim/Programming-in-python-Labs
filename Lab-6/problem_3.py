# Lab 06 - Problem 3: Access a list element by a user-given index
# Topics: IndexError, ValueError, try, except, else

fruits = ["apple", "banana", "cherry", "mango", "orange"]
print("List:", fruits)
print(f"Valid indexes: 0 to {len(fruits) - 1} (negative indexes count from the end)")

try:
    index = int(input("Enter an index: "))
    item = fruits[index]
except ValueError:
    print("Invalid input: the index must be a whole number, for example 2.")
except IndexError:
    print(f"Index out of range: the list has only {len(fruits)} items.")
else:
    print(f"Element at index {index}: {item}")
