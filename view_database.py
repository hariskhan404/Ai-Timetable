import sqlite3
import pandas as pd

conn = sqlite3.connect("timetable.db")

df = pd.read_sql_query("""
SELECT
course_id,
course_type
FROM courses
LIMIT 10
""", conn)

print(df)

conn.close()