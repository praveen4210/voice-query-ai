# create_db.py
import sqlite3

# Connect to DB (creates file if not exists) in the same folder
conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    salary INTEGER,
    age INTEGER
)
""")

# Insert sample data
employees = [
    ("Alice", "IT", 75000, 29),
    ("Bob", "HR", 60000, 35),
    ("Charlie", "Finance", 82000, 40),
    ("David", "IT", 90000, 32),
    ("Eva", "Marketing", 70000, 28)
]

cursor.executemany("INSERT INTO employees (name, department, salary, age) VALUES (?, ?, ?, ?)", employees)

# Commit and close
conn.commit()
conn.close()

print("✅ Database created successfully with sample employees!")
