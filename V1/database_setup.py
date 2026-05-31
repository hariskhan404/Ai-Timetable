import sqlite3

# Connect database
conn = sqlite3.connect("timetable.db")

# Create cursor
cursor = conn.cursor()

# =========================
# CREATE TABLE
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS timetable (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    section TEXT,
    day TEXT,
    time TEXT,
    teacher TEXT,
    course TEXT,
    room TEXT
)
""")

print("Database and table created successfully")

# Save changes
conn.commit()

# Close connection
conn.close()