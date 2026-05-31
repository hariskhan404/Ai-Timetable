import sqlite3
import pandas as pd

# =========================
# CONNECT DATABASE
# =========================

conn = sqlite3.connect("timetable.db")

cursor = conn.cursor()

# =========================
# CREATE TABLE
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS teacher_courses (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    teacher_id TEXT,

    course_id TEXT
)
""")

# =========================
# LOAD DATA
# =========================

teachers_df = pd.read_excel(
    "data.xlsx",
    sheet_name="Teachers"
)

courses_df = pd.read_excel(
    "data.xlsx",
    sheet_name="Courses"
)

# =========================
# AUTO ASSIGN BASED ON DOMAIN
# =========================

for _, teacher in teachers_df.iterrows():

    teacher_domain = str(teacher['domain']).strip()

    teacher_id = str(teacher['teacher_id'])

    # Match same domain courses
    matched_courses = courses_df[
        courses_df['domain'] == teacher_domain
    ]

    for _, course in matched_courses.iterrows():

        course_id = str(course['course_id'])

        cursor.execute("""
        INSERT INTO teacher_courses(
            teacher_id,
            course_id
        )
        VALUES (?, ?)
        """, (
            teacher_id,
            course_id
        ))

# =========================
# SAVE
# =========================

conn.commit()

print("\nTeacher-course mapping created successfully")

conn.close()

# import sqlite3

# conn = sqlite3.connect("timetable.db")
# cursor = conn.cursor()

# mappings = [

# ('T032','C008'),

# ('T032','C014'),

# ('T032','C015'),

# ('T033','C029'),

# ('T033','C031'),
# ('T033','C032'),

# ('T038','C045'),

# ('T037','C048'),

# ('T034','C059'),
# ('T034','C060'),

# ('T040','C063')

# ]

# cursor.executemany("""

# INSERT INTO teacher_courses
# (
#     teacher_id,
#     course_id
# )

# VALUES (?, ?)

# """, mappings)

# conn.commit()

# print("Teacher Mappings Added")

# conn.close()