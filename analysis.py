import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_PATH = os.path.join("data", "attendance.csv")
OUTPUT_DIR = "output"


def run_analysis():
  if not os.path.exists(CSV_PATH):
    print("Error: data/attendance.csv not found. Run generate_data.py first.")
    return

  os.makedirs(OUTPUT_DIR, exist_ok=True)

  df = pd.read_csv(CSV_PATH)
  raw_count = len(df)
  df.drop_duplicates(inplace=True)
  df.dropna(subset=["Date", "Roll_No", "Subject", "Status"], inplace=True)
  df = df[df["Status"].isin(["Present", "Absent"])]
  clean_count = len(df)

  df["Is_Present"] = (df["Status"] == "Present").astype(int)

  student_stats = (
      df.groupby(["Roll_No", "Student_Name"])["Is_Present"]
      .mean()
      .mul(100)
      .round(2)
      .reset_index(name="Attendance_Pct")
  )
  defaulters = student_stats[student_stats["Attendance_Pct"] < 75.0]
  subject_stats = df.groupby("Subject")["Is_Present"].mean().mul(100).round(2)
  daily_stats = df.groupby("Date")["Is_Present"].mean().mul(100).round(2)

  pct_array = student_stats["Attendance_Pct"].to_numpy()
  mean_att = round(float(np.mean(pct_array)), 2)
  median_att = round(float(np.median(pct_array)), 2)
  std_att = round(float(np.std(pct_array)), 2)

  # Chart 1: Subject-wise Bar Chart
  plt.figure(figsize=(7, 4))
  subject_stats.plot(kind="bar", color=["#2b5c8f", "#388e3c", "#f57c00"])
  plt.title("Average Attendance % by Subject")
  plt.ylabel("Attendance (%)")
  plt.ylim(0, 100)
  plt.xticks(rotation=0)
  plt.tight_layout()
  plt.savefig(os.path.join(OUTPUT_DIR, "subject_bar.png"))
  plt.close()

  # Chart 2: Day-wise Trend Line
  plt.figure(figsize=(7, 4))
  daily_stats.plot(kind="line", marker="o", color="#1976d2", linewidth=2)
  plt.title("Day-Wise Attendance Trend")
  plt.ylabel("Attendance (%)")
  plt.xlabel("Date")
  plt.ylim(0, 100)
  plt.grid(True, linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(os.path.join(OUTPUT_DIR, "daily_trend.png"))
  plt.close()

  # Chart 3: Overall Status Pie Chart
  plt.figure(figsize=(5, 5))
  status_counts = df["Status"].value_counts()
  status_counts.plot(
      kind="pie",
      autopct="%1.1f%%",
      colors=["#4caf50", "#e53935"],
      startangle=90,
  )
  plt.title("Overall Present vs Absent Ratio")
  plt.ylabel("")
  plt.tight_layout()
  plt.savefig(os.path.join(OUTPUT_DIR, "status_pie.png"))
  plt.close()

  insights_path = os.path.join(OUTPUT_DIR, "insights.txt")
  with open(insights_path, "w", encoding="utf-8") as f:
    f.write("=== SMART ATTENDANCE TRACKER: DATA INSIGHTS ===\n")
    f.write(f"Records Loaded: {raw_count} | Cleaned Records: {clean_count}\n")
    f.write(f"Class Mean Attendance: {mean_att}%\n")
    f.write(f"Class Median Attendance: {median_att}%\n")
    f.write(f"Standard Deviation: {std_att}%\n\n")
    f.write("--- Subject-Wise Attendance ---\n")
    for subj, val in subject_stats.items():
      f.write(f"  * {subj}: {val}%\n")
    f.write("\n--- Defaulters (< 75% Attendance) ---\n")
    if defaulters.empty:
      f.write("  None! All students are above 75%.\n")
    else:
      for _, row in defaulters.iterrows():
        f.write(
            f"  * {row['Roll_No']} ({row['Student_Name']}):"
            f" {row['Attendance_Pct']}%\n"
        )

  print(
      "\nAnalysis complete! Generated 3 charts and insights.txt inside /output."
  )