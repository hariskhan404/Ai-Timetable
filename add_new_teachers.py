import sqlite3

conn = sqlite3.connect("timetable.db")
cursor = conn.cursor()

teachers = [

    ('T031', 'Dr. Arshad Mehmood', 'Physics', 'Senior'),
    ('T032', "Ma'am Sarah Khan", 'Humanities', 'Senior'),
    ('T033', 'Sir Rizwan Ahmed', 'Computer Science', 'Junior'),
    ('T034', 'Sir Kamran Akmal', 'Hardware', 'Senior'),
    ('T035', "Ma'am Mahnoor Baloch", 'Web Development', 'Junior'),
    ('T036', 'Sir Shehzad Roy', 'Mobile Development', 'Senior'),
    ('T037', 'Dr. Nabeel Qureshi', 'Management', 'Senior'),
    ('T038', "Ma'am Maya Ali", 'Cloud Computing', 'Junior'),
    ('T039', 'Sir Gohar Mumtaz', 'Research', 'Senior'),
    ('T040', 'Dr. Mansha Pasha', 'Humanities', 'Senior')

]

cursor.executemany("""

INSERT INTO teachers
(
    teacher_id,
    teacher_name,
    domain,
    faculty_type
)

VALUES (?, ?, ?, ?)

""", teachers)

conn.commit()

print("Teachers Added Successfully")

conn.close()

