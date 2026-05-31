import pandas as pd

# Read CSV
df = pd.read_csv("timetable.csv")

# Remove empty rows
df = df.dropna(how='all')

# Remove empty columns
df = df.dropna(axis=1, how='all')

for index, row in df.iterrows():

    print("ROW:", index)

    for col in df.columns:

        value = row[col]

        if pd.notna(value):

            print(f"{col} => {value}")


cell = """
Mr. Samad Tunio
Object Oriented Programming
"""

parts = cell.split("\n")

print(parts)

if pd.notna(value):

    parts = str(value).split("\n")

    if len(parts) >= 2:

        teacher = parts[0]
        course = parts[1]

        print("Teacher:", teacher)
        print("Course:", course)