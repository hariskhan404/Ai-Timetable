# fitness.py

import sqlite3


def calculate_fitness(chromosome):

    conn = sqlite3.connect(
        "timetable.db"
    )

    cursor = conn.cursor()

    # ==========================
    # TRACKERS
    # ==========================

    teacher_usage = set()

    room_usage = set()

    section_usage = set()

    teacher_conflicts = 0

    room_conflicts = 0

    section_conflicts = 0

    lunch_break_violations = 0

    # availability_violations = 0

    teacher_course_violations = 0

    # ==========================
    # FACULTY LOAD TRACKING
    # ==========================

    senior_theory_courses = {}

    junior_lab_courses = {}

    # ==========================
    # LUNCH BREAK SLOTS
    # ==========================

    lunch_slots = {

        "S006",
        "S015",
        "S024",
        "S033"

    }

    # ==========================
    # PROCESS CHROMOSOME
    # ==========================

    for gene in chromosome:

        semester = gene[0]

        section = gene[1]

        course_id = gene[2]

        teacher_id = gene[3]

        room_id = gene[4]

        slot_id = gene[5]

        # ==========================
        # HARD CONSTRAINT
        # TEACHER MUST BE ELIGIBLE
        # ==========================

        cursor.execute("""

        SELECT id

        FROM teacher_courses

        WHERE teacher_id = ?

        AND course_id = ?

        """,

        (
            teacher_id,
            course_id
        ))

        result = cursor.fetchone()

        if result is None:

            teacher_course_violations += 1

        # ==========================
        # HARD CONSTRAINT 1
        # TEACHER CLASH
        # ==========================

        teacher_key = (

            teacher_id,
            slot_id

        )

        if teacher_key in teacher_usage:

            teacher_conflicts += 1

        else:

            teacher_usage.add(
                teacher_key
            )

        # ==========================
        # HARD CONSTRAINT 2
        # ROOM CLASH
        # ==========================

        room_key = (

            room_id,
            slot_id

        )

        if room_key in room_usage:

            room_conflicts += 1

        else:

            room_usage.add(
                room_key
            )

        # ==========================
        # HARD CONSTRAINT 3
        # SECTION CLASH
        # ==========================

        section_key = (

            semester,
            section,
            slot_id

        )

        if section_key in section_usage:

            section_conflicts += 1

        else:

            section_usage.add(
                section_key
            )

        # ==========================
        # HARD CONSTRAINT 4
        # LUNCH BREAK
        # ==========================

        if slot_id in lunch_slots:

            lunch_break_violations += 1

        # ==========================
        # HARD CONSTRAINT 5
        # TEACHER AVAILABILITY
        # ==========================

        # cursor.execute("""

        # SELECT id

        # FROM unavailable_slots

        # WHERE entity_type = 'teacher'

        # AND entity_id = ?

        # AND slot_id = ?

        # """,

        # (

        #     teacher_id,
        #     slot_id

        # ))

        # result = cursor.fetchone()

        # if result:

        #     availability_violations += 1

        # ==========================
        # FACULTY TYPE
        # ==========================

        cursor.execute("""

        SELECT faculty_type

        FROM teachers

        WHERE teacher_id = ?

        """,

        (teacher_id,))

        result = cursor.fetchone()

        if result is None:

            continue

        faculty_type = result[0]

        # ==========================
        # COURSE TYPE
        # ==========================

        cursor.execute("""

        SELECT course_type

        FROM courses

        WHERE course_id = ?

        """,

        (course_id,))

        result = cursor.fetchone()

        if result is None:

            continue

        course_type = result[0]

        # ==========================
        # HARD CONSTRAINT 6
        # SENIOR FACULTY LOAD
        # ==========================

        if faculty_type.lower() == "senior":

            if course_type.lower() == "theory":

                if teacher_id not in senior_theory_courses:

                    senior_theory_courses[
                        teacher_id
                    ] = set()

                senior_theory_courses[
                    teacher_id
                ].add(course_id)

        # ==========================
        # HARD CONSTRAINT 7
        # JUNIOR FACULTY LOAD
        # ==========================

        elif faculty_type.lower() == "junior":

            if course_type.lower() == "lab":

                if teacher_id not in junior_lab_courses:

                    junior_lab_courses[
                        teacher_id
                    ] = set()

                junior_lab_courses[
                    teacher_id
                ].add(course_id)

    # ==========================
    # SENIOR LOAD VIOLATIONS
    # ==========================

    senior_load_violations = 0

    for teacher_id in senior_theory_courses:

        total_courses = len(

            senior_theory_courses[
                teacher_id
            ]

        )

        if total_courses > 4:

            senior_load_violations += (

                total_courses - 4

            )

    # ==========================
    # JUNIOR LOAD VIOLATIONS
    # ==========================

    junior_load_violations = 0

    for teacher_id in junior_lab_courses:

        total_courses = len(

            junior_lab_courses[
                teacher_id
            ]

        )

        if total_courses > 5:

            junior_load_violations += (

                total_courses - 5

            )

    # ==========================
    # TOTAL PENALTY
    # ==========================

    total_conflicts = (

    teacher_conflicts * 100 +

    room_conflicts * 100 +

    section_conflicts * 100 +

    teacher_course_violations * 100 +

    lunch_break_violations * 50 +

    senior_load_violations * 20 +

    junior_load_violations * 20
)

    # ==========================
    # FITNESS
    # ==========================

    fitness = 1000 / (

        1 + total_conflicts

    )

    conn.close()

    return fitness