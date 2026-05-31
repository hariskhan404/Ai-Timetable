def calculate_fitness(schedule):

    total_classes = len(schedule)

    teacher_conflicts = 0
    room_conflicts = 0
    section_conflicts = 0
    consecutive_bonus = 0

    teacher_slots = {}
    room_slots = {}
    section_slots = {}
    teacher_days = {}

    for row in schedule:

        teacher_key = (row["teacher_id"], row["slot_id"])
        room_key = (row["room_id"], row["slot_id"])
        section_key = (row["semester"], row["section"], row["slot_id"])

        if teacher_key in teacher_slots:
            teacher_conflicts += 1
        else:
            teacher_slots[teacher_key] = True

        if room_key in room_slots:
            room_conflicts += 1
        else:
            room_slots[room_key] = True

        if section_key in section_slots:
            section_conflicts += 1
        else:
            section_slots[section_key] = True

        # Bonus: teacher not overloaded in one day
        day = row["slot_id"][:-2] if len(row["slot_id"]) > 2 else row["slot_id"]
        teacher_day_key = (row["teacher_id"], row["slot_id"][:4])
        teacher_days[teacher_day_key] = teacher_days.get(teacher_day_key, 0) + 1
        if teacher_days[teacher_day_key] <= 3:
            consecutive_bonus += 2

    total_conflicts = (
        teacher_conflicts +
        room_conflicts +
        section_conflicts
    )

    fitness = (
        total_classes * 10
        - total_conflicts * 50
        + consecutive_bonus
    )

    return max(fitness, 0)