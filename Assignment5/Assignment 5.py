# Program Name: Assignment 5.py
# Course: IT3883
# Student Name: Julien McDaniel
# Assignment Number: Assignment 5
# Due Date: 11/20/2026
# Purpose: Read daily temperature readings into a SQLite database. Use SQL to calculate and print the average temperatures for Sunday and Thursday separately.


import sqlite3
from pathlib import Path

# Find the folder containing this program, regardless of the terminal folder.
folder = Path(__file__).resolve().parent

# Connect to a database saved beside this program.
connection = sqlite3.connect(folder / "temperatures.db")
cursor = connection.cursor()

# Create the table with the required fields.
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Temperatures (
        ID INTEGER PRIMARY KEY,
        Day_Of_Week TEXT,
        Temperature_Value REAL
    )
""")

# Read all nonblank lines from the input file beside this program.
with open(folder / "Assignment5input.txt", "r") as input_file:
    readings = input_file.readlines()

# Clear old readings so rerunning the program does not create duplicates.
cursor.execute("DELETE FROM Temperatures")

# Split each line into a day and temperature, then insert the reading.
for line in readings:
    if not line.strip():
        continue

    day, temperature = line.split()
    cursor.execute("""
        INSERT INTO Temperatures (Day_Of_Week, Temperature_Value)
        VALUES (?, ?)
    """, (day, float(temperature)))

# Save the inserted readings.
connection.commit()

# Calculate and display a separate SQL average for each requested day.
for day in ("Sunday", "Thursday"):
    cursor.execute("""
        SELECT AVG(Temperature_Value)
        FROM Temperatures
        WHERE Day_Of_Week = ?
    """, (day,))

    average = cursor.fetchone()[0]
    if average is None:
        print(f"No temperature readings found for {day}.")
    else:
        print(f"Average temperature for {day}: {average:.2f}")

# Close the database connection.
connection.close()
