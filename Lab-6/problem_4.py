# Lab 06 - Problem 4: Create, write, read and append files in a specified directory
# Topics: open() modes r / w / a / x, with statement, FileNotFoundError, FileExistsError, os.makedirs

import os

folder = input("Enter a directory name (press Enter for 'lab6_files'): ").strip() or "lab6_files"
file_path = os.path.join(folder, "notes.txt")

# 1. Make sure the directory exists.
try:
    os.makedirs(folder)
    print(f"Directory created: {folder}")
except FileExistsError:
    print(f"Directory already exists: {folder}")

# 2. Write (w): creates the file, or replaces its content if it already exists.
try:
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("Hello Python!\n")
        file.write("This line was written with mode 'w'.\n")
    print(f"Written: {file_path}")
except OSError as error:
    print("Could not write the file:", error)

# 3. Append (a): adds to the end without deleting what is there.
try:
    with open(file_path, "a", encoding="utf-8") as file:
        file.write("This line was added with mode 'a'.\n")
    print(f"Appended to: {file_path}")
except OSError as error:
    print("Could not append to the file:", error)

# 4. Read (r): show the whole file.
try:
    with open(file_path, "r", encoding="utf-8") as file:
        print("\n--- Content of notes.txt ---")
        print(file.read(), end="")
        print("----------------------------\n")
except FileNotFoundError:
    print("The file to read does not exist.")

# 5. Create (x): only works if the file does NOT exist yet.
try:
    with open(file_path, "x", encoding="utf-8") as file:
        file.write("New file")
except FileExistsError:
    print(f"Mode 'x' refused: {file_path} already exists, so it was not overwritten.")

new_path = os.path.join(folder, "new_file.txt")
try:
    with open(new_path, "x", encoding="utf-8") as file:
        file.write("Created with mode 'x'.\n")
    print(f"Created with mode 'x': {new_path}")
except FileExistsError:
    print(f"Mode 'x' refused: {new_path} already exists (run the program a second time to see this).")

# 6. Error cases the program must survive.
print("\n--- Error handling tests ---")
try:
    with open(os.path.join(folder, "missing.txt"), "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("Missing file: missing.txt does not exist in", folder)

try:
    with open(os.path.join("no_such_folder", "notes.txt"), "w", encoding="utf-8") as file:
        file.write("test")
except FileNotFoundError:
    print("Missing directory: 'no_such_folder' does not exist, so the file cannot be created there.")
finally:
    print("File operations finished.")
