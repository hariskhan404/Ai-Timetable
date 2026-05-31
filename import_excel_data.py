import pandas as pd
import sqlite3

# =========================
# CONNECT DATABASE
# =========================

conn = sqlite3.connect("timetable.db")

cursor = conn.cursor()

# =========================
# LOAD EXCEL FILE
# =========================

excel_file = "data.xlsx"

# =========================
# LOAD TEACHERS SHEET
# =========================

teachers_df = pd.read_excel(
    excel_file,
    sheet_name="Teachers"
)

print("\nTEACHERS DATA")
print(teachers_df.head())

# Insert teachers
for _, row in teachers_df.iterrows():

    cursor.execute("""
INSERT INTO teachers(
    teacher_id,
    teacher_name,
    domain,
    faculty_type
)
VALUES (?, ?, ?, ?)
""", (
    str(row['teacher_id']),
    str(row['teacher_name']),
    str(row['domain']),
    str(row['faculty'])
))

# =========================
# LOAD COURSES SHEET
# =========================

courses_df = pd.read_excel(
    excel_file,
    sheet_name="Courses"
)

print("\nCOURSES DATA")
print(courses_df.head())

# Insert courses
for _, row in courses_df.iterrows():

   cursor.execute("""
INSERT INTO courses(
    course_id,
    course_name,
    domain,
    course_type,
    credit_hours
)
VALUES (?, ?, ?, ?, ?)
""", (
    str(row['course_id']),
    str(row['course_name']),
    str(row['domain']),
    str(row['type']),
    int(row['credit_hours'])
))

# =========================
# LOAD ROOMS SHEET
# =========================

rooms_df = pd.read_excel(
    excel_file,
    sheet_name="Rooms"
)

print("\nROOMS DATA")
print(rooms_df.head())

# Insert rooms
for _, row in rooms_df.iterrows():

    cursor.execute("""
INSERT INTO rooms(
    room_id,
    room_name,
    room_type,
    capacity
)
VALUES (?, ?, ?, ?)
""", (
    str(row['room_id']),
    str(row['room_name']),
    str(row['room_type']),
    int(row['capacity'])
))

# =========================
# LOAD TIMESLOTS SHEET
# =========================

timeslots_df = pd.read_excel(
    excel_file,
    sheet_name="TimeSlots"
)

print("\nTIMESLOTS DATA")
print(timeslots_df.head())

# Insert timeslots
for _, row in timeslots_df.iterrows():

    cursor.execute("""
INSERT INTO timeslots(
    slot_id,
    day,
    start_time,
    end_time
)
VALUES (?, ?, ?, ?)
""", (
    str(row['slot_id']),
    str(row['day']),
    str(row['start']),
    str(row['end'])
))

# =========================
# LOAD SEMESTER COURSES SHEET
# =========================

semester_df = pd.read_excel(
    excel_file,
    sheet_name="SemesterCourses"
)

print("\nSEMESTER COURSES DATA")
print(semester_df.head())

   # Insert semester courses
for _, row in semester_df.iterrows():

    cursor.execute("""
    INSERT INTO semester_courses(
        semester,
        section,
        course_id
    )
    VALUES (?, ?, ?)
    """, (
        str(row['semester']),
        str(row['section']),
        str(row['course_id'])
    ))

    result = cursor.fetchone()

    # Skip if course missing
    if result is None:
        continue

    course_id = result[0]

    cursor.execute("""
    INSERT INTO semester_courses(
        semester,
        section,
        course_id
    )
    VALUES (?, ?, ?)
    """, (
        str(row['semester']),
        str(row['section']),
        course_id
    ))

# =========================
# LOAD SECTIONS
# =========================

sections_df = pd.read_excel(
    excel_file,
    sheet_name="Sections"
)

print("\nSECTIONS DATA")
print(sections_df.head())

for _, row in sections_df.iterrows():

    cursor.execute("""
    INSERT INTO sections(
        section_id,
        semester,
        section,
        student_count
    )
    VALUES (?, ?, ?, ?)
    """, (
        str(row['section_id']),
        str(row['semester']),
        str(row['section']),
        int(row['student_count'])
    ))

# =========================
# SAVE DATABASE
# =========================

conn.commit()

print("\n========================")
print("ALL EXCEL DATA IMPORTED")
print("========================")

conn.close()