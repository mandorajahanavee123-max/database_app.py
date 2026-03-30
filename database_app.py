# Import sqlite3
import sqlite3

# Step 1: Connect to database (creates file if not exists)
conn = sqlite3.connect("students.db")

# Step 2: Create cursor object
cursor = conn.cursor()

# Step 3: Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

print("Table created successfully")

# Step 4: Insert records (Parameterized Query)
students_data = [
    ("Jahanavee", 21, "Python"),
    ("Rahul", 22, "Java"),
    ("Sneha", 20, "Data Science")
]

cursor.executemany("INSERT INTO students (name, age, course) VALUES (?, ?, ?)", students_data)

print("Data inserted successfully")

# Step 5: Fetch records
cursor.execute("SELECT * FROM students")
records = cursor.fetchall()

print("\n--- Student Records ---")
for row in records:
    print(row)

# Step 6: Update record
cursor.execute("UPDATE students SET age = ? WHERE name = ?", (23, "Rahul"))
print("\nRecord updated successfully")

# Step 7: Delete record
cursor.execute("DELETE FROM students WHERE name = ?", ("Sneha",))
print("Record deleted successfully")

# Step 8: Fetch again after update & delete
cursor.execute("SELECT * FROM students")
updated_records = cursor.fetchall()

print("\n--- Updated Records ---")
for row in updated_records:
    print(row)

# Step 9: Commit changes
conn.commit()

# Step 10: Close connection
conn.close()

print("\nDatabase operations completed successfully")