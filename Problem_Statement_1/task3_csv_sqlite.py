import csv
import sqlite3

# Connect to database
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# Create table
cursor.execute("""CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT)""")
cursor.execute("Delete from students")

# Read CSV once and insert records
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)

        cursor.execute( "INSERT INTO students (name, email) VALUES (?, ?)",(row["Name"], row["Email"]))

connection.commit()

# Display database records
cursor.execute("SELECT * FROM students")

for record in cursor.fetchall():
    print(record)

connection.close()