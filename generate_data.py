import csv
import os
import random

os.makedirs("data", exist_ok=True)

students = [
    ("2026CSE01", "Aarav Sharma"),
    ("2026CSE02", "Diya Verma"),
    ("2026CSE03", "Rohan Gupta"),
    ("2026CSE04", "Ananya Singh"),
    ("2026CSE05", "Kabir Mehta"),
    ("2026CSE06", "Sneha Nair"),
    ("2026CSE07", "Vikram Rao"),
    ("2026CSE08", "Priya Das"),
]

subjects = ["Python", "Linear Algebra", "Engineering Physics"]
dates = [
    "2026-11-01",
    "2026-11-02",
    "2026-11-03",
    "2026-11-04",
    "2026-11-05",
    "2026-11-06",
    "2026-11-07",
]

rows = []
for date in dates:
  for roll, name in students:
    subject = random.choice(subjects)
    status = "Present" if random.random() < 0.78 else "Absent"
    rows.append([date, roll, name, subject, status])

# Pandas cleaning test karne ke liye thoda duplicate/missing data
rows.append(rows[0])
rows.append(rows[5])
rows.append(["2026-11-07", "2026CSE01", "Aarav Sharma", "Python", ""])

with open("data/attendance.csv", mode="w", newline="", encoding="utf-8") as f:
  writer = csv.writer(f)
  writer.writerow(["Date", "Roll_No", "Student_Name", "Subject", "Status"])
  writer.writerows(rows)

print(f"Generated {len(rows)} records in data/attendance.csv")