from generate_population import population
from fitness import calculate_fitness

import sqlite3
import random

# =========================
# EVALUATE POPULATION
# =========================

fitness_scores = []

for chromosome in population:

    fitness = calculate_fitness(chromosome)

    fitness_scores.append(
        (chromosome, fitness)
    )

# =========================
# SORT BY FITNESS
# =========================

fitness_scores.sort(
    key=lambda x: x[1],
    reverse=True
)

# =========================
# SELECT TOP 50%
# =========================

selected_parents = fitness_scores[:5]

print("\n========================")
print("BEST PARENTS")
print("========================")

for i, parent in enumerate(selected_parents):

    print(
        f"Parent {i+1} "
        f"=> Fitness = {parent[1]}"
    )

# =========================
# CROSSOVER
# =========================

parent1 = selected_parents[0][0]
parent2 = selected_parents[1][0]

crossover_point = random.randint(
    1,
    len(parent1) - 1
)

child = (

    parent1[:crossover_point]

    +

    parent2[crossover_point:]

)

print("\n========================")
print("CROSSOVER")
print("========================")

print(
    "Parent1 Genes:",
    len(parent1)
)

print(
    "Parent2 Genes:",
    len(parent2)
)

print(
    "Child Genes:",
    len(child)
)

print(
    "Crossover Point:",
    crossover_point
)

# =========================
# MUTATION
# =========================

mutation_index = random.randint(
    0,
    len(child) - 1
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

# -------------------------
# MUTATE TEACHER
# -------------------------

if mutation_type == "teacher":

    cursor.execute("""
    SELECT teacher_id
    FROM teachers
    """)

    teachers = [

        row[0]

        for row in cursor.fetchall()
    ]

    gene[3] = random.choice(
        teachers
    )

# -------------------------
# MUTATE ROOM
# -------------------------

elif mutation_type == "room":

    cursor.execute("""
    SELECT room_id
    FROM rooms
    """)

    rooms = [

        row[0]

        for row in cursor.fetchall()
    ]

    gene[4] = random.choice(
        rooms
    )

# -------------------------
# MUTATE SLOT
# -------------------------

else:

    cursor.execute("""
    SELECT slot_id
    FROM timeslots
    """)

    slots = [

        row[0]

        for row in cursor.fetchall()
    ]

    gene[5] = random.choice(
        slots
    )

conn.close()

child[mutation_index] = tuple(
    gene
)

print("\n========================")
print("MUTATION")
print("========================")

print(
    "Gene Index:",
    mutation_index
)

print(
    "Mutation Type:",
    mutation_type
)

print(
    "Mutated Gene:"
)

print(
    child[mutation_index]
)

# =========================
# CHILD FITNESS
# =========================

child_fitness = calculate_fitness(
    child
)

print("\n========================")
print("CHILD FITNESS")
print("========================")

print(
    "Fitness:",
    child_fitness
)