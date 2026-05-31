import sqlite3

conn = sqlite3.connect("timetable.db")

cursor = conn.cursor()

# =========================
# TEACHERS
# =========================

cursor.execute("""
CREATE TABLE teachers (

    teacher_id TEXT PRIMARY KEY,

    teacher_name TEXT,

    domain TEXT,

    faculty_type TEXT
)
""")

# =========================
# COURSES
# =========================

cursor.execute("""
CREATE TABLE courses (

    course_id TEXT PRIMARY KEY,

    course_name TEXT,

    domain TEXT,

    course_type TEXT,

    credit_hours INTEGER
)
""")

# =========================
# ROOMS
# =========================

cursor.execute("""
CREATE TABLE rooms (

    room_id TEXT PRIMARY KEY,

    room_name TEXT,

    room_type TEXT,

    capacity INTEGER
)
""")

# =========================
# TIMESLOTS
# =========================

cursor.execute("""
CREATE TABLE timeslots (

    slot_id TEXT PRIMARY KEY,

    day TEXT,

    start_time TEXT,

    end_time TEXT
)
""")

# =========================
# SECTIONS
# =========================

cursor.execute("""
CREATE TABLE sections (

    section_id TEXT PRIMARY KEY,

    semester TEXT,

    section TEXT,

    student_count INTEGER
)
""")

# =========================
# SEMESTER COURSES
# =========================

cursor.execute("""
CREATE TABLE semester_courses (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    semester TEXT,

    section TEXT,

    course_id TEXT,

    FOREIGN KEY(course_id)
    REFERENCES courses(course_id)
)
""")

# =========================
# TEACHER COURSES
# =========================

cursor.execute("""
CREATE TABLE teacher_courses (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    teacher_id TEXT,

    course_id TEXT
)
""")

# =========================
# SCHEDULES
# =========================

cursor.execute("""
CREATE TABLE schedules (

    schedule_id INTEGER PRIMARY KEY AUTOINCREMENT,

    semester TEXT,

    section TEXT,

    course_id TEXT,

    teacher_id TEXT,

    room_id TEXT,

    slot_id TEXT
)
""")

conn.commit()

print("Professional database created successfully")

conn.close()