import sqlite3
import random

from fitness import calculate_fitness

population = []

POPULATION_SIZE = 10

# ==========================
# LUNCH BREAK SLOTS
# ==========================

LUNCH_SLOTS = [

    "S006",
    "S015",
    "S024",
    "S033"

]

# ==========================
# CONNECT DATABASE
# ==========================

conn = sqlite3.connect(
    "timetable.db"
)

cursor = conn.cursor()

# ==========================
# LOAD ALL ROOMS
# ==========================

cursor.execute("""

SELECT room_id

FROM rooms

""")

all_rooms = [

    row[0]

    for row in cursor.fetchall()

]

# ==========================
# LOAD ALL TIMESLOTS
# ==========================

cursor.execute("""

SELECT slot_id

FROM timeslots

""")

all_slots = [

    row[0]

    for row in cursor.fetchall()

]

# ==========================
# REMOVE LUNCH SLOTS
# ==========================

available_slots = [

    slot

    for slot in all_slots

    if slot not in LUNCH_SLOTS

]

# ==========================
# LOAD SEMESTER COURSES
# ==========================

cursor.execute("""

SELECT

    semester,
    section,
    course_id

FROM semester_courses

""")

courses = cursor.fetchall()

# ==========================
# CREATE POPULATION
# ==========================

for solution_id in range(
    POPULATION_SIZE
):

    chromosome = []

    for semester, section, course_id in courses:

        # ======================
        # VALID TEACHERS
        # ======================

        cursor.execute("""

        SELECT teacher_id

        FROM teacher_courses

        WHERE course_id = ?

        """,

        (course_id,))

        teachers = [

            row[0]

            for row in cursor.fetchall()

        ]

        if not teachers:
            continue

        # ======================
        # RANDOM ASSIGNMENTS
        # ======================

        teacher_id = random.choice(
            teachers
        )

        room_id = random.choice(
            all_rooms
        )

        slot_id = random.choice(
            available_slots
        )

        chromosome.append(

            (

                semester,
                section,
                course_id,

                teacher_id,
                room_id,
                slot_id

            )

        )

    # ======================
    # FITNESS
    # ======================

    fitness = calculate_fitness(
        chromosome
    )

    print(

        f"Solution {solution_id+1} "
        f"=> Fitness = {fitness}"

    )

    population.append(
        chromosome
    )

# ==========================
# CLOSE DB
# ==========================

conn.close()

print("\nPopulation Created")
print(
    "Population Size:",
    len(population)
)