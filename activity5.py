# %%
from pathlib import Path

# Step 2: Define a custom folder in your Documents directory
output_dir = Path.home() / "Documents" / "Surname_Activity_5"
output_dir.mkdir(exist_ok=True)  # Creates folder if missing

# Step 3: Define the file path
file_path = output_dir / "Act5_example.txt"

# Step 4: Write text to the file
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, Welcome to Python Programming!\n")
    file.write("File saved safely with pathlib.\n")
    file.write("Python makes file handling easy!\n")

# Step 5: Confirm that the file is saved
print(f"File saved to: {file_path.resolve()}")

# %%
from pathlib import Path

# Make sure this matches your earlier file location
file_path = Path.home() / "Documents" / "Surname_Activity_5" / "Act5_example.txt"

# Step 1: Read the entire file content if it exists
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("File content:\n", content)

# Step 2: Read line-by-line (only lines with "Python")
print("\nLines containing 'Python':")
with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        if "Python" in line:
            print(f"Line {line_number}: {line.strip()}")

# Step 3: Count words per line using split()
print("\nWord count per line:")
with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        word_count = len(line.split())
        print(f"Line {line_number}: {word_count} words")
# %%
from pathlib import Path

file_path = Path.home() / "Documents" / "Surname_Activity_5" / "Act5_example.txt"

# Step 1: Append a single line
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nThis line was added!")

print("Single line appended successfully.")
# %%
lines_to_add = [
    "\nLine added using writelines() 1",
    "\nLine added using writelines() 2",
    "\nLine added using writelines() 3"
]

with open(file_path, "a", encoding="utf-8") as file:
    file.writelines(lines_to_add)

print("Multiple lines appended successfully.")
# %%
user_input = input("Enter text to append to the file: ")

with open(file_path, "a", encoding="utf-8") as file:
    file.write("\n" + user_input)

print("User input appended successfully.")

# %%
from pathlib import Path
from datetime import datetime
import shutil

# Step 1: Define working directory
backup_dir = Path.home() / "Documents" / "PythonFiles"
backup_dir.mkdir(exist_ok=True)

# Step 2: Add surname to backup naming
SURNAME = "DelRosario"

# Step 3: Function to write file with backup
def write_with_backup(filename: str, content: str):
    file_path = backup_dir / filename

    # Create backup if file exists
    if file_path.exists():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{file_path.stem}_{SURNAME}_backup_{timestamp}{file_path.suffix}"
        backup_path = file_path.with_name(backup_name)

        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")

    # Write new content
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"File saved: {file_path.name}")

# %%
print("=== File Operations Demo ===")

print("\n1. Creating new file:")
write_with_backup("demo.txt", "Initial content")

print("\n2. Updating file (with backup):")
write_with_backup("demo.txt", "Updated content")

print("\n3. Reading file:")
print(read_file("demo.txt"))

# %%
def list_backups(filename: str):
    file_stem = Path(filename).stem

    print(f"\nBackups for {filename}:")
    found = False

    for backup in backup_dir.glob(f"{file_stem}*backup*"):
        print("-", backup.name)
        found = True

    if not found:
        print("No backups found.")

# %%
choice = input("Do you want to overwrite or append? (o/a): ").lower()

if choice == "o":
    write_with_backup("demo.txt", "User chose overwrite content")
elif choice == "a":
    existing = read_file("demo.txt")
    write_with_backup("demo.txt", existing + "\nUser appended this line")
else:
    print("Invalid choice")

# %%
5. Menu-Driven File Manager 
# Step 1: Import required modules 
from pathlib import Path 
from datetime import datetime 
import shutil 
# Step 2: Define your custom working directory in Documents 
backup_dir = Path.home() / "Documents" / "PythonFiles" 
backup_dir.mkdir(exist_ok=True)  # Create folder if it doesn’t exist 
# Step 3: Define the menu-driven file manager 
def file_manager(): 
file_name = input("Enter filename (e.g., notes.txt): ") 
file_path = backup_dir / file_name 
while True: 
print("\n--- MENU ---") 
print("1. Write to file") 
print("2. Append to file") 
print("3. Read file") 
print("4. Backup file") 
print("5. Exit") 
choice = input("Choose an option (1-5): ") 
if choice == "1": 
content = input("Enter content to write:\n") 
with open(file_path, "w", encoding="utf-8") as f: 
f.write(content) 
print("File written successfully.") 
elif choice == "2": 
more = input("Enter content to append:\n") 
with open(file_path, "a", encoding="utf-8") as f: 
f.write("\n" + more) 
print("Content appended.") 
elif choice == "3": 
if file_path.exists(): 
with open(file_path, "r", encoding="utf-8") as f: 
print("\nFile Content:\n", f.read()) 
Evaluation Copy  
4 
Strictly for TUP ECE students only 
else: 
print("File not found.") 
elif choice == "4": 
if file_path.exists(): 
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") 
backup_file = file_path.with_name( 
f"{file_path.stem}_backup_{timestamp}{file_path.suffix}" 
) 
shutil.copy2(file_path, backup_file) 
print(f"Backup created: {backup_file.name}") 
else: 
print("Cannot backup. File does not exist.") 
elif choice == "5": 
print("Exiting the file manager.") 
break 
else: 
print("Invalid choice. Please try again.") 
# Step 4: Run the menu-driven tool 
if __name__ == "__main__": 
file_manager() 
Try It: 
• Change the working directory to Surname_Activity_5. 
• Add a 6th menu option to list all backup files. 
• Modify the backup name to include your surname. 
• Test writing, appending, and reading with different file names. 
• Observe the result by using a different file extension (e.g., .md, .csv).

# %%
from pathlib import Path

student_id = "2025-0924"
student_name = "Roxanne Del Rosario"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(
    f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!"
)

print(f"File created and text written at: {file_path}")

# %%
# Read File Content
from pathlib import Path

student_id = "2025-0924"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"intro_{student_id}.txt"

if file_path.exists():
    content = file_path.read_text(encoding="utf-8")
    print(content)
else:
    print("File does not exist.")

# %%
# Append to a File
from pathlib import Path

student_id = "2025-0924"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

with file_path.open("a", encoding="utf-8") as f:
    f.write("\nThis is a new line.")

print(f"Line appended to: {file_path}")

# %%
# Write Multiple Lines
from pathlib import Path

student_id = "2025-0924"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"lines_{student_id}.txt"

lines = ["Line 1", "Line 2", "Line 3"]

with file_path.open("w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Multiple lines written to: {file_path}")

# %%
# Read File Line by Line
from pathlib import Path

student_id = "2025-0924"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

if file_path.exists():
    with file_path.open("r", encoding="utf-8") as f:
        for line in f:
            print(line.strip())
else:
    print("File does not exist.")

# %%
# Count Words in File
from pathlib import Path

student_id = "2025-0924"
student_name = "Roxanne Del Rosario"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

if file_path.exists():
    text = file_path.read_text(encoding="utf-8")
    word_count = len(text.split())

    print(f"{student_name} (ID: {student_id}) - Word count in file '{file_path.name}': {word_count}")
else:
    print("File does not exist.")

# %%
from pathlib import Path

student_id = "2025-0924"
student_name = "Roxanne Del Rosario"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(
    f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!",
    encoding="utf-8"
)

print(f"File created and text written at: {file_path}")

# %%
import shutil
from pathlib import Path

student_id = "2025-0924"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

# Define source and destination
src = documents_path / f"intro_{student_id}.txt"
dst = documents_path / f"intro_copy_{student_id}.txt"

# Copy file (with safety check)
if src.exists():
    shutil.copy(src, dst)
    print(f"File copied successfully from {src.name} to {dst.name}.")
else:
    print("Source file does not exist.")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define directory path
documents_path = Path.home() / "Documents" / "Activity_5_Files"

# Define old and new file paths
old_file = documents_path / f"intro_copy_{student_id}.txt"
new_file = documents_path / f"intro_renamed_{student_id}.txt"

# Rename file safely
if old_file.exists():
    old_file.rename(new_file)
    print(f"File renamed successfully from {old_file.name} to {new_file.name}.")
else:
    print("File to rename does not exist.")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define file path
documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"intro_renamed_{student_id}.txt"

# Check and delete file if it exists
if file_path.exists():
    file_path.unlink()
    print(f"File deleted successfully from: {file_path}")
else:
    print(f"No file found to delete at: {file_path}")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define base and new directory paths
documents_path = Path.home() / "Documents" / "Activity_5_Files"
new_dir = documents_path / f"data_{student_id}"

# Create the new directory
new_dir.mkdir(parents=True, exist_ok=True)

print(f"Subdirectory created at: {new_dir}")

# %%
import json
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define directory path
documents_path = Path.home() / "Documents" / "Activity_5_Files"
data_dir = documents_path / f"data_{student_id}"
data_dir.mkdir(parents=True, exist_ok=True)

# Sample data
data = {
    "name": "Roxanne Del Rosario",
    "age": 21,
    "course": "Python Programming"
}

# Write JSON file
file_path = data_dir / f"student_{student_id}.json"

with file_path.open("w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print(f"JSON file written at: {file_path}")

# %%
import json
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define the path to the JSON file
file_path = (
    Path.home()
    / "Documents"
    / "Activity_5_Files"
    / f"data_{student_id}"
    / f"student_{student_id}.json"
)

# Read and display JSON content
if file_path.exists():
    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    print(data)
else:
    print("JSON file does not exist.")

# %%
import csv
from pathlib import Path

# Personal details
student_id = "2025-0924"
student_name = "Roxanne Del Rosario"

# Define directory and file path
documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"students_{student_id}.csv"

documents_path.mkdir(parents=True, exist_ok=True)

# Sample data to write
rows = [
    ["Name", "Student ID", "Score"],
    ["Anna", "2025-1001", 90],
    ["Ben", "2025-1002", 85],
    [student_name, student_id, 95]
]

# Write CSV file
with file_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"CSV file created at: {file_path}")

# %%
import csv
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define the file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"students_{student_id}.csv"

# Read and display CSV content
if file_path.exists():
    with file_path.open("r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)
else:
    print("CSV file does not exist.")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define a path to a file that does not exist
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"missing_file_{student_id}.txt"

# Attempt to read the file and handle error
try:
    print(file_path.read_text(encoding="utf-8"))
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define directory path
documents_path = Path.home() / "Documents" / "Activity_5_Files"

# Find all .txt files in the directory
txt_files = list(documents_path.glob("*.txt"))

# Display count and file names
print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path}")

for file in txt_files:
    print(file.name)

# %%
import time
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

# Retrieve and display file metadata
if file_path.exists():
    stat = file_path.stat()

    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    print(f"File {file_path.name} not found for Student ID: {student_id}")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before reading
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines), encoding="utf-8")
    print(f"Sample file created for Student ID: {student_id}")

# Read, process, and rewrite file with numbered uppercase lines
lines = file_path.read_text(encoding="utf-8").splitlines()

with file_path.open("w", encoding="utf-8") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print(f"Lines formatted and updated in file: {file_path}")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before processing
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines), encoding="utf-8")
    print(f"Sample file created for Student ID: {student_id}")

# Read, reverse, and overwrite the file
lines = file_path.read_text(encoding="utf-8").splitlines()
lines.reverse()

with file_path.open("w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"File lines reversed for Student ID: {student_id}")

# %%
from pathlib import Path

# Personal details
student_id = "2025-0924"

# Define file paths
documents_path = Path.home() / "Documents" / "Activity_5_Files"

f1 = documents_path / f"intro_{student_id}.txt"
f2 = documents_path / f"lines_{student_id}.txt"
merged = documents_path / f"merged_{student_id}.txt"

documents_path.mkdir(parents=True, exist_ok=True)

# Ensure both source files exist
if not f1.exists():
    f1.write_text(f"Welcome {student_id} to File Handling in Python!", encoding="utf-8")
    print(f"Sample intro file created for Student ID: {student_id}")

if not f2.exists():
    f2.write_text("Line 1\nLine 2\nLine 3", encoding="utf-8")
    print(f"Sample lines file created for Student ID: {student_id}")

# Merge contents of both files
with merged.open("w", encoding="utf-8") as mf:
    mf.write(f1.read_text(encoding="utf-8"))
    mf.write("\n")
    mf.write(f2.read_text(encoding="utf-8"))

print(f"Files merged successfully for Student ID: {student_id}")

# %%
