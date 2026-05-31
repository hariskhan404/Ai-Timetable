import sqlite3
import random

# =========================
# CONNECT DATABASE
# =========================

conn = sqlite3.connect("timetable.db")
cursor = conn.cursor()

# =========================
# CLEAR OLD SCHEDULE
# =========================

cursor.execute("DELETE FROM schedules")

# =========================
# LOAD SEMESTER COURSES
# =========================

cursor.execute("""
SELECT semester, section, course_id
FROM semester_courses
""")

semester_courses = cursor.fetchall()

# =========================
# LOAD TIMESLOTS
# =========================

cursor.execute("""
SELECT slot_id
FROM timeslots
""")

all_slots = [x[0] for x in cursor.fetchall()]

# =========================
# TRACK USAGE
# =========================

teacher_slot_usage = set()
room_slot_usage = set()
section_slot_usage = set()

# =========================
# GENERATE SCHEDULE
# =========================

for semester, section, course_id in semester_courses:

    # -------------------------
    # COURSE DETAILS
    # -------------------------

    cursor.execute("""
    SELECT course_type, credit_hours
    FROM courses
    WHERE course_id = ?
    """, (course_id,))

    result = cursor.fetchone()

    if result is None:
        continue

    course_type = result[0]
    credit_hours = result[1]

    # -------------------------
    # TEACHERS
    # -------------------------

    cursor.execute("""
    SELECT teacher_id
    FROM teacher_courses
    WHERE course_id = ?
    """, (course_id,))

    teacher_list = [x[0] for x in cursor.fetchall()]

    if not teacher_list:
        print(f"No teacher found for {course_id}")
        continue

    # -------------------------
    # STUDENT COUNT
    # -------------------------

    cursor.execute("""
    SELECT student_count
    FROM sections
    WHERE semester = ?
    AND section = ?
    """, (semester, section))

    result = cursor.fetchone()

    if result is None:
        continue

    student_count = result[0]

    # -------------------------
    # ROOMS
    # -------------------------

    if course_type.lower() == "lab":

        cursor.execute("""
        SELECT room_id
        FROM rooms
        WHERE room_type='Lab'
        AND capacity >= ?
        """, (student_count,))

    else:

        cursor.execute("""
        SELECT room_id
        FROM rooms
        WHERE room_type='Classroom'
        AND capacity >= ?
        """, (student_count,))

    room_list = [x[0] for x in cursor.fetchall()]

    if not room_list:
        print(f"No room found for {course_id}")
        continue

    # -------------------------
    # SCHEDULE ACCORDING TO
    # CREDIT HOURS
    # -------------------------

    for lecture in range(credit_hours):

        scheduled = False

        random.shuffle(all_slots)

        for slot_id in all_slots:

            teacher_id = random.choice(teacher_list)
            room_id = random.choice(room_list)

            teacher_key = (teacher_id, slot_id)

            room_key = (room_id, slot_id)

            section_key = (
                semester,
                section,
                slot_id
            )

            # -------------------------
            # CONFLICT CHECKS
            # -------------------------

            if teacher_key in teacher_slot_usage:
                continue

            if room_key in room_slot_usage:
                continue

            if section_key in section_slot_usage:
                continue

            # -------------------------
            # RESERVE SLOT
            # -------------------------

            teacher_slot_usage.add(teacher_key)
            room_slot_usage.add(room_key)
            section_slot_usage.add(section_key)

            # -------------------------
            # INSERT
            # -------------------------

            cursor.execute("""
            INSERT INTO schedules(
                semester,
                section,
                course_id,
                teacher_id,
                room_id,
                slot_id
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
                semester,
                section,
                course_id,
                teacher_id,
                room_id,
                slot_id
            ))

            scheduled = True
            break

        if not scheduled:

            print(
                f"Could not schedule "
                f"{course_id} "
                f"({semester}-{section})"
            )

# =========================
# SAVE
# =========================

conn.commit()

cursor.execute("""
SELECT COUNT(*)
FROM schedules
""")

total = cursor.fetchone()[0]

print("\n========================")
print("SMART SCHEDULE CREATED")
print("========================")
print(f"Total Entries: {total}")

conn.close()