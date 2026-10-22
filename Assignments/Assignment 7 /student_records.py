
import sqlite3

# Connect to the database
conn = sqlite3.connect("StudentRecords.db")
cursor = conn.cursor()

# Remove the old table
cursor.execute("DROP TABLE IF EXISTS StudentRecords")

# Create the table
cursor.execute("""
CREATE TABLE StudentRecords (
    ID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER NOT NULL,
    Major TEXT NOT NULL
)
""")

# Add five students
students = [
    ("Alice Johnson", 19, "Computer Science"),
    ("Michael Smith", 20, "Mathematics"),
    ("Sarah Brown", 18, "Cybersecurity"),
    ("David Wilson", 21, "Information Technology"),
    ("Emily Davis", 20, "Software Engineering")
]

cursor.executemany("""
INSERT INTO StudentRecords (Name, Age, Major)
VALUES (?, ?, ?)
""", students)

conn.commit()

# Print students without their IDs
print("\nStudent Records:")
cursor.execute("SELECT Name, Age, Major FROM StudentRecords")

for row in cursor.fetchall():
    print("Name:", row[0], "| Age:", row[1], "| Major:", row[2])

# Ask whether to add a student
while True:
    answer = input(
        "\nDo you want to add a new student? (yes/no): "
    ).strip().lower()

    if answer == "yes" or answer == "no":
        break

    print("Please enter yes or no.")

if answer == "yes":

    # Get a non-empty name
    while True:
        name = input("Enter the student's name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    # Get a whole-number age
    while True:
        age_input = input("Enter the student's age: ").strip()

        try:
            age = int(age_input)
            if age > 0:
                break
            print("Age must be a positive whole number.")
        except ValueError:
            print("Please enter a whole number.")

    # Get a non-empty major
    while True:
        major = input("Enter the student's major: ").strip()
        if major:
            break
        print("Major cannot be empty.")

    # Insert the new student using placeholders
    cursor.execute("""
    INSERT INTO StudentRecords (Name, Age, Major)
    VALUES (?, ?, ?)
    """, (name, age, major))

    conn.commit()
    print("New student added successfully!")

conn.close()