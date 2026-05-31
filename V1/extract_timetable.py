import pandas as pd

# =========================
# LOAD CSV
# =========================

df = pd.read_csv("timetable.csv")

# Remove fully empty rows/columns
df = df.dropna(how='all')
df = df.dropna(axis=1, how='all')

# Reset index
df = df.reset_index(drop=True)

print("CSV LOADED SUCCESSFULLY")

# =========================
# STORAGE
# =========================

cleaned_data = []

# =========================
# FIND ALL SECTIONS
# =========================

for index, row in df.iterrows():

    first_col = str(row[df.columns[0]])

    # =========================
    # DETECT SECTION NAME
    # =========================

    section_name = None

    for col in df.columns:

        value = str(row[col])

        # Detect section
        if "BS-" in value:

            section_name = value.strip()

            print("\n====================")
            print("SECTION FOUND:", section_name)
            print("====================")

            # =========================
            # NEXT ROW = TIMESLOTS
            # =========================

            timeslot_row = df.iloc[index + 1]

            timeslots = {}

            for c in df.columns:

                val = timeslot_row[c]

                if pd.notna(val):

                    timeslots[c] = str(val)

            print("\nTIMESLOTS:")
            print(timeslots)

            # =========================
            # NEXT 6 ROWS = DAYS
            # =========================

            for i in range(index + 2, index + 8):

                if i >= len(df):
                    break

                day_row = df.iloc[i]

                day = str(day_row[df.columns[0]]).strip()

                # Ignore invalid rows
                valid_days = ["Mo", "Tu", "We", "Th", "Fr", "Sa"]

                if day not in valid_days:
                    continue

                print("\nDAY:", day)

                # =========================
                # SCAN ALL CELLS
                # =========================

                for c in df.columns:

                    cell_value = day_row[c]

                    if pd.isna(cell_value):
                        continue

                    parts = str(cell_value).split("\n")

                    # Skip invalid cells
                    if len(parts) < 3:
                        continue

                    # =========================
                    # EXTRACT DATA
                    # =========================

                    teacher = parts[0].strip()

                    room = parts[-1].strip()

                    course = " ".join(parts[1:-1]).strip()

                    time = timeslots.get(c, "Unknown")

                    # =========================
                    # FINAL RECORD
                    # =========================

                    record = {
                        "section": section_name,
                        "day": day,
                        "time": time,
                        "teacher": teacher,
                        "course": course,
                        "room": room
                    }

                    cleaned_data.append(record)

                    print("\nRECORD FOUND:")
                    print(record)

# =========================
# CREATE CLEAN DATAFRAME
# =========================

clean_df = pd.DataFrame(cleaned_data)

# =========================
# SAVE CSV
# =========================

clean_df.to_csv("clean_timetable.csv", index=False)

print("\n========================")
print("CLEAN CSV GENERATED")
print("========================")

print(clean_df)