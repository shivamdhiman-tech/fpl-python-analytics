import numpy as np
import pandas as pd


def main():
  # Read the number of student records
  n = int(input().strip())

  records = []
  for _ in range(n):
    parts = input().strip().split()
    name = parts[0]
    m1, m2, m3, attendance = map(float, parts[1:])
    records.append({
        "Name": name,
        "Mark1": m1,
        "Mark2": m2,
        "Mark3": m3,
        "Attendance": attendance,
    })

  # Load records into a Pandas DataFrame
  df = pd.DataFrame(records)

  # Calculate unrounded student averages
  df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

  # Determine Pass/Fail status (every mark >= 40 and attendance >= 75)
  passed_mask = (
      (df["Mark1"] >= 40)
      & (df["Mark2"] >= 40)
      & (df["Mark3"] >= 40)
      & (df["Attendance"] >= 75)
  )
  df["Result"] = np.where(passed_mask, "Pass", "Fail")

  # Calculate summary statistics using unrounded averages
  class_avg = df["Average"].mean()
  topper_idx = df["Average"].idxmax()  # idxmax() selects first occurrence on ties
  topper_name = df.loc[topper_idx, "Name"]
  topper_avg = df.loc[topper_idx, "Average"]

  pass_count = int((df["Result"] == "Pass").sum())
  failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()
  failed_str = ", ".join(failed_students) if failed_students else "None"

  # Display console output
  print(f"Class Average: {class_avg:.2f}")
  print(f"Topper: {topper_name} ({topper_avg:.2f})")
  print(f"Passed Count: {pass_count}")
  print(f"Failed Students: {failed_str}")

  # Format Average to two decimal places before saving CSV report
  report_df = df.copy()
  report_df["Average"] = report_df["Average"].map(lambda x: f"{x:.2f}")
  report_df.to_csv("student_report.csv", index=False)


if __name__ == "__main__":
  main()
