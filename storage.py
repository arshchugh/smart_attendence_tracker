import csv
import os
from models import Student, VALID_STATUSES, validate_roll_no

CSV_PATH = os.path.join("data", "attendance.csv")


def load_students_from_csv() -> dict[str, Student]:
  """Reads attendance.csv and returns a dict of {roll_no: Student}."""
  students: dict[str, Student] = {}
  if not os.path.exists(CSV_PATH):
    return students

  with open(CSV_PATH, mode="r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
      roll = row.get("Roll_No", "").strip().upper()
      name = row.get("Student_Name", "").strip()
      subject = row.get("Subject", "").strip()
      status = row.get("Status", "").strip()

      if not roll or status not in VALID_STATUSES:
        continue

      if roll not in students:
        students[roll] = Student(roll, name)
      students[roll].mark_attendance(subject, status)

  return students


def append_attendance_record(
    date: str, roll_no: str, name: str, subject: str, status: str
):
  """Appends a single attendance record to data/attendance.csv."""
  os.makedirs("data", exist_ok=True)
  file_exists = os.path.exists(CSV_PATH)
  roll_no = validate_roll_no(roll_no)

  with open(CSV_PATH, mode="a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if not file_exists:
      writer.writerow(["Date", "Roll_No", "Student_Name", "Subject", "Status"])
    writer.writerow(
        [date, roll_no, name.strip().title(), subject.strip(), status]
    )


def get_sorted_students(students: dict[str, Student]) -> list[Student]:
  """Sorts students by attendance % (lowest first) using a lambda key."""
  return sorted(students.values(), key=lambda s: s.get_overall_percentage())


def get_defaulters(
    students: dict[str, Student], threshold: float = 75.0
) -> list[Student]:
  """Uses a list comprehension to filter students below 75%."""
  return [
      s
      for s in get_sorted_students(students)
      if s.get_overall_percentage() < threshold
  ]