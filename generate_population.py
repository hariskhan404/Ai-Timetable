import sqlite3
import random

DB_NAME = "timetable.db"


def create_random_schedule():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM schedules")

    cursor.execute("""
    SELECT semester, section, course_id
    FROM semester_courses
    """)

    semester_courses = cursor.fetchall()

    cursor.execute("""
    SELECT slot_id
    FROM timeslots
    """)

    all_slots = [x[0] for x in cursor.fetchall()]

    teacher_slot_usage = set()
    room_slot_usage = set()
    section_slot_usage = set()

    total_inserted = 0

    for semester, section, course_id in semester_courses:

        cursor.execute("""
        SELECT teacher_id
        FROM teacher_courses
        WHERE course_id=?
        """, (course_id,))

        teacher_list = [x[0] for x in cursor.fetchall()]

        if not teacher_list:
            continue

        cursor.execute("""
        SELECT course_type
        FROM courses
        WHERE course_id=?
        """, (course_id,))

        course_type = cursor.fetchone()[0]

        cursor.execute("""
        SELECT student_count
        FROM sections
        WHERE semester=?
        AND section=?
        """, (semester, section))

        student_count = cursor.fetchone()[0]

        if course_type.lower() == "lab":

            cursor.execute("""
            SELECT room_id
            FROM rooms
            WHERE room_type='Lab'
            """)
        else:

            cursor.execute("""
            SELECT room_id
            FROM rooms
            WHERE room_type='Classroom'
            """)

        room_list = [x[0] for x in cursor.fetchall()]

        if not room_list:
            continue

        random.shuffle(all_slots)

        scheduled = False

        for slot_id in all_slots:

            teacher_id = random.choice(teacher_list)
            room_id = random.choice(room_list)

            teacher_key = (teacher_id, slot_id)
            room_key = (room_id, slot_id)
            section_key = (semester, section, slot_id)

            if teacher_key in teacher_slot_usage:
                continue

            if room_key in room_slot_usage:
                continue

            if section_key in section_slot_usage:
                continue

            teacher_slot_usage.add(teacher_key)
            room_slot_usage.add(room_key)
            section_slot_usage.add(section_key)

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
            """,
            (
                semester,
                section,
                course_id,
                teacher_id,
                room_id,
                slot_id
            ))

            total_inserted += 1
            scheduled = True

            break

    conn.commit()
    conn.close()

    return total_inserted


if __name__ == "__main__":

    classes = create_random_schedule()

    print("\nPopulation Member Created")
    print("Classes Scheduled:", classes)