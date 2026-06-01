from generate_population import population
from fitness import calculate_fitness

import sqlite3
import random

GENERATIONS = 20

best_solution = None
best_fitness = 0

for generation in range(GENERATIONS):

    # =========================
    # FITNESS EVALUATION
    # =========================

    fitness_scores = []

    for chromosome in population:

        fitness = calculate_fitness(chromosome)

        fitness_scores.append(
            (chromosome, fitness)
        )

    # =========================
    # SORT
    # =========================

    fitness_scores.sort(
        key=lambda x: x[1],
        reverse=True
    )

    # =========================
    # BEST OF GENERATION
    # =========================

    generation_best = fitness_scores[0]

    if generation_best[1] > best_fitness:

        best_solution = generation_best[0]
        best_fitness = generation_best[1]

    print(
        f"Generation {generation+1} "
        f"=> Best Fitness = "
        f"{generation_best[1]}"
    )

    # =========================
    # SELECT TOP 50%
    # =========================

    selected_parents = fitness_scores[:5]

    new_population = []

    while len(new_population) < len(population):

        parent1 = random.choice(
            selected_parents
        )[0]

        parent2 = random.choice(
            selected_parents
        )[0]

        # =====================
        # CROSSOVER
        # =====================

        crossover_point = random.randint(
            1,
            len(parent1)-1
        )

        child = (

            parent1[:crossover_point]

            +

            parent2[crossover_point:]

        )

        child = list(child)

        # =====================
        # MUTATION
        # =====================

        mutation_index = random.randint(
            0,
            len(child)-1
        )

        gene = list(
            child[mutation_index]
        )

        conn = sqlite3.connect(
            "timetable.db"
        )

        cursor = conn.cursor()

        mutation_type = random.choice(
            [
                "teacher",
                "room",
                "slot"
            ]
        )

        if mutation_type == "teacher":

            course_id = gene[2]

            cursor.execute("""

            SELECT teacher_id

            FROM teacher_courses

            WHERE course_id = ?

            """,

            (course_id,))

            teachers = [

                x[0]

                for x in cursor.fetchall()

            ]

            if teachers:

                gene[3] = random.choice(
                    teachers
                )

        elif mutation_type == "room":

            cursor.execute("""
            SELECT room_id
            FROM rooms
            """)

            rooms = [
                x[0]
                for x in cursor.fetchall()
            ]

            gene[4] = random.choice(
                rooms
            )

        else:

            cursor.execute("""
            SELECT slot_id
            FROM timeslots
            """)

            slots = [

                x[0]

                for x in cursor.fetchall()

                if x[0] not in
                [
                    "S006",
                    "S015",
                    "S024",
                    "S033"
                ]
            ]

            gene[5] = random.choice(
                slots
            )

        conn.close()

        child[mutation_index] = tuple(
            gene
        )

        new_population.append(
            child
        )

    population = new_population

# =========================
# FINAL RESULT
# =========================

print("\n========================")
print("FINAL RESULT")
print("========================")

print(
    "Best Fitness:",
    best_fitness
)

print(
    "Total Genes:",
    len(best_solution)
)
# =========================
# SAVE BEST TIMETABLE
# =========================

import pandas as pd
import sqlite3

conn = sqlite3.connect("timetable.db")
cursor = conn.cursor()

data = []

for gene in best_solution:

    semester = gene[0]
    section = gene[1]

    course_id = gene[2]
    teacher_id = gene[3]
    room_id = gene[4]
    slot_id = gene[5]

    # ---------------------
    # Course Name
    # ---------------------

    cursor.execute("""
    SELECT course_name
    FROM courses
    WHERE course_id = ?
    """, (course_id,))

    course_name = cursor.fetchone()[0]

    # ---------------------
    # Teacher Name
    # ---------------------

    cursor.execute("""
    SELECT teacher_name
    FROM teachers
    WHERE teacher_id = ?
    """, (teacher_id,))

    teacher_name = cursor.fetchone()[0]

    # ---------------------
    # Room Name
    # ---------------------

    cursor.execute("""
    SELECT room_name
    FROM rooms
    WHERE room_id = ?
    """, (room_id,))

    room_name = cursor.fetchone()[0]

    # ---------------------
    # Slot Details
    # ---------------------

    cursor.execute("""
    SELECT day,start_time,end_time
    FROM timeslots
    WHERE slot_id = ?
    """, (slot_id,))

    day,start_time,end_time = cursor.fetchone()

    data.append({

        "Semester": semester,

        "Section": section,

        "Course": course_name,

        "Teacher": teacher_name,

        "Room": room_name,

        "Day": day,

        "Start Time": start_time,

        "End Time": end_time

    })

df = pd.DataFrame(data)

df.to_csv(
    "best_timetable.csv",
    index=False
)

conn.close()

print("\nTimetable Saved:")
print("best_timetable.csv")