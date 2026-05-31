import sqlite3
import pandas as pd

conn = sqlite3.connect("timetable.db")

query = """
SELECT course_id, course_name
FROM courses
WHERE course_id NOT IN
(
    SELECT DISTINCT course_id
    FROM teacher_courses
)
"""

df = pd.read_sql_query(query, conn)

print(df)

conn.close()