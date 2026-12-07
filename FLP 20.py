import io
import pandas as pd

# Sample input built in so it runs immediately
sample_input = """4
Aarav 85 90
Diya 58 80
Rohan 92 78
Sneha 74 70"""

lines = sample_input.strip().splitlines()
n = int(lines[0])

records = []
for line in lines[1 : n + 1]:
    parts = line.split()
    name = parts[0]
    marks = float(parts[1])
    attendance = float(parts[2])

    marks = int(marks) if marks.is_integer() else marks
    attendance = int(attendance) if attendance.is_integer() else attendance
    records.append({'Name': name, 'Marks': marks, 'Attendance': attendance})

df = pd.DataFrame(records, columns=['Name', 'Marks', 'Attendance'])
eligible_df = df[(df['Marks'] >= 60) & (df['Attendance'] >= 75)]

if eligible_df.empty:
    print('No Eligible Students')
else:
    sorted_df = eligible_df.sort_values(
        by=['Marks', 'Name'], ascending=[False, True]
    )
    print('Eligible Students:')
    print(sorted_df.to_string(index=False))
    print(f'Total Eligible Count: {len(sorted_df)}')
