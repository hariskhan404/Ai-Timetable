import sqlite3
import random

# =========================
# CONNECT DATABASE
# =========================

conn = sqlite3.connect("timetable.db")

cursor = conn.cursor()

# =========================
# LOAD ALL DATA
# =========================

cursor.execute("SELECT id FROM sections")
sections = [x[0] for x in cursor.fetchall()]

cursor.execute("SELECT id FROM teachers")
teachers = [x[0] for x in cursor.fetchall()]

cursor.execute("SELECT id FROM courses")
courses = [x[0] for x in cursor.fetchall()]

cursor.execute("SELECT id FROM rooms")
rooms = [x[0] for x in cursor.fetchall()]

cursor.execute("SELECT id FROM timeslots")
timeslots = [x[0] for x in cursor.fetchall()]

# =========================
# CLEAR OLD GENERATED DATA
# =========================

cursor.execute("DELETE FROM schedules")

# =========================
# GENERATE RANDOM TIMETABLE
# =========================

for section in sections:

    # Each section gets random courses
    selected_courses = random.sample(
        courses,
        min(6, len(courses))
    )

    for course in selected_courses:

        teacher = random.choice(teachers)

        room = random.choice(rooms)

        timeslot = random.choice(timeslots)

        # Insert schedule
        cursor.execute("""
        INSERT INTO schedules(
            section_id,
            teacher_id,
            course_id,
            room_id,
            timeslot_id
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            section,
            teacher,
            course,
            room,
            timeslot
        ))

# =========================
# SAVE
# =========================

conn.commit()

print("Random timetable generated successfully")

conn.close()