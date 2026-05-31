import sqlite3
import pandas as pd

# =========================
# CONNECT DATABASE
# =========================

conn = sqlite3.connect("timetable.db")

# =========================
# LOAD COMPLETE TIMETABLE
# =========================

query = """
SELECT

    s.schedule_id,
    s.semester,
    s.section,

    c.course_name,

    t.teacher_name,

    r.room_name,

    ts.day,
    ts.start_time,
    ts.end_time,

    s.slot_id

FROM schedules s

JOIN courses c
ON s.course_id = c.course_id

JOIN teachers t
ON s.teacher_id = t.teacher_id

JOIN rooms r
ON s.room_id = r.room_id

JOIN timeslots ts
ON s.slot_id = ts.slot_id
"""

df = pd.read_sql_query(query, conn)

# =========================
# FULL TIMETABLE
# =========================

print("\n========================")
print("FULL TIMETABLE")
print("========================\n")

print(df)

# =========================
# TEACHER CLASHES
# =========================

teacher_clashes = (
    df.groupby(
        ['teacher_name', 'slot_id']
    )
    .size()
    .reset_index(name='count')
)

teacher_clashes = teacher_clashes[
    teacher_clashes['count'] > 1
]

print("\n========================")
print("TEACHER CLASHES")
print("========================\n")

if len(teacher_clashes) == 0:
    print("No teacher clashes found")
else:
    print(teacher_clashes)

# =========================
# ROOM CLASHES
# =========================

room_clashes = (
    df.groupby(
        ['room_name', 'slot_id']
    )
    .size()
    .reset_index(name='count')
)

room_clashes = room_clashes[
    room_clashes['count'] > 1
]

print("\n========================")
print("ROOM CLASHES")
print("========================\n")

if len(room_clashes) == 0:
    print("No room clashes found")
else:
    print(room_clashes)

# =========================
# SECTION CLASHES
# =========================

section_clashes = (
    df.groupby(
        ['semester', 'section', 'slot_id']
    )
    .size()
    .reset_index(name='count')
)

section_clashes = section_clashes[
    section_clashes['count'] > 1
]

print("\n========================")
print("SECTION CLASHES")
print("========================\n")

if len(section_clashes) == 0:
    print("No section clashes found")
else:
    print(section_clashes)

# =========================
# TOTAL CONFLICTS
# =========================

total_conflicts = (
    len(teacher_clashes)
    + len(room_clashes)
    + len(section_clashes)
)

fitness = 1 / (1 + total_conflicts)

print("\n========================")
print("SUMMARY")
print("========================\n")

print("Total Scheduled Classes :", len(df))
print("Teacher Clashes         :", len(teacher_clashes))
print("Room Clashes            :", len(room_clashes))
print("Section Clashes         :", len(section_clashes))
print("Total Conflicts         :", total_conflicts)
print("Fitness Score           :", fitness)

conn.close()