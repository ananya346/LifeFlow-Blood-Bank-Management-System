
import sqlite3
import os

# Get the location of the current project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database file location
DATABASE = os.path.join(BASE_DIR, "blood_bank.db")


# Connect to the database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database tables
def initialize_database():

    connection = get_db_connection()
    cursor = connection.cursor()

    # Donor details table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            city TEXT NOT NULL
        )
    """)

    # Blood inventory table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blood_inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            blood_group TEXT UNIQUE NOT NULL,
            units INTEGER NOT NULL DEFAULT 0
        )
    """)

    # Blood requests table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blood_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            units INTEGER NOT NULL,
            hospital TEXT NOT NULL,
            contact TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)

    # Add all eight blood groups initially
    blood_groups = [
        "A+", "A-", "B+", "B-",
        "AB+", "AB-", "O+", "O-"
    ]

    for group in blood_groups:
        cursor.execute("""
            INSERT OR IGNORE INTO blood_inventory
            (blood_group, units)
            VALUES (?, 0)
        """, (group,))

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()
