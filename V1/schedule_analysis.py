import sqlite3
import pandas as pd

# =========================
# CONNECT DATABASE
# =========================

conn = sqlite3.connect("timetable.db")

# =========================
# LOAD FULL SCHEDULE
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
    ts.end_time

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

print("\n========================")
print("FULL SCHEDULE")
print("========================")
print(df)

# =========================
# TEACHER CLASHES
# =========================

teacher_clashes = df.groupby(
    ['teacher_name', 'day', 'start_time']
).size().reset_index(name='count')

teacher_clashes = teacher_clashes[
    teacher_clashes['count'] > 1
]

print("\n========================")
print("TEACHER CLASHES")
print("========================")

if len(teacher_clashes) == 0:
    print("No teacher clashes found")
else:
    print(teacher_clashes)

# =========================
# ROOM CLASHES
# =========================

room_clashes = df.groupby(
    ['room_name', 'day', 'start_time']
).size().reset_index(name='count')

room_clashes = room_clashes[
    room_clashes['count'] > 1
]

print("\n========================")
print("ROOM CLASHES")
print("========================")

if len(room_clashes) == 0:
    print("No room clashes found")
else:
    print(room_clashes)

# =========================
# SECTION CLASHES
# =========================

section_clashes = df.groupby(
    ['semester', 'section', 'day', 'start_time']
).size().reset_index(name='count')

section_clashes = section_clashes[
    section_clashes['count'] > 1
]

print("\n========================")
print("SECTION CLASHES")
print("========================")

if len(section_clashes) == 0:
    print("No section clashes found")
else:
    print(section_clashes)

# =========================
# TEACHER WORKLOAD
# =========================

teacher_workload = df.groupby(
    'teacher_name'
).size().reset_index(name='total_classes')

teacher_workload = teacher_workload.sort_values(
    by='total_classes',
    ascending=False
)

print("\n========================")
print("TEACHER WORKLOAD")
print("========================")
print(teacher_workload)

# =========================
# ROOM UTILIZATION
# =========================

room_utilization = df.groupby(
    'room_name'
).size().reset_index(name='total_classes')

room_utilization = room_utilization.sort_values(
    by='total_classes',
    ascending=False
)

print("\n========================")
print("ROOM UTILIZATION")
print("========================")
print(room_utilization)

# =========================
# SCHEDULED COURSES COUNT
# =========================

total_scheduled = len(df)

print("\n========================")
print("SUMMARY")
print("========================")

print("Total Scheduled Classes :", total_scheduled)
print("Teacher Clashes         :", len(teacher_clashes))
print("Room Clashes            :", len(room_clashes))
print("Section Clashes         :", len(section_clashes))

conn.close()