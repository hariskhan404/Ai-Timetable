import sqlite3
import pandas as pd

# Connect DB
conn = sqlite3.connect("timetable.db")

# Read table
# df = pd.read_sql_query("SELECT * FROM timetable", conn)
# df = pd.read_sql_query("SELECT * FROM teachers", conn)
# df = pd.read_sql_query("SELECT * FROM courses", conn)
# df = pd.read_sql_query("SELECT * FROM timeslots", conn)
# df = pd.read_sql_query("SELECT * FROM rooms", conn)
# df = pd.read_sql_query("SELECT * FROM schedules", conn)
# df = pd.read_sql_query("SELECT COUNT(*) FROM semester_courses;", conn)
# df = pd.read_sql_query("SELECT COUNT(*) FROM sections;", conn)

# print(df)

# cursor = conn.cursor()
# cursor.execute("""
# UPDATE rooms
# SET capacity = 60
# WHERE room_type='Lab'
# """)

# conn.commit()

# print("Lab capacities updated.")

# cursor.execute("""
# SELECT COUNT(*)
# FROM semester_courses
# """)

# print(cursor.fetchone()[0])

# df = pd.read_sql_query(
#     "SELECT room_type, COUNT(*) total FROM rooms GROUP BY room_type",
#     conn
# )

# print(df)

# df = pd.read_sql_query("""
# SELECT *
# FROM rooms
# WHERE room_type='Lab'
# """, conn)

# print(df)

# df = pd.read_sql_query("""
# SELECT *
# FROM teacher_courses
# """, conn)

# print(df.shape)
# print(df.head())

# df = pd.read_sql_query("""
# SELECT
# SUM(credit_hours) AS total_hours
# FROM courses
# """, conn)

df = pd.read_sql_query("""
SELECT COUNT(DISTINCT course_id)
FROM teacher_courses
""", conn)

print(df)

conn.close()