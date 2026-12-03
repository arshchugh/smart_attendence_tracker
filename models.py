import re

VALID_STATUSES = ("Present", "Absent")


class InvalidRollNumberError(Exception):
  """Raised when roll number does not match format YYYYCSEXX (e.g., 2026CSE01)."""

  pass


def validate_roll_no(roll_no: str) -> str:
  roll_no = roll_no.strip().upper()
  if not re.match(r"^\d{4}[A-Z]{2,4}\d{2,3}$", roll_no):
    raise InvalidRollNumberError(
        f"Invalid roll number '{roll_no}'. Expected format like 2026CSE01."
    )
  return roll_no


def count_present_recursive(records: list) -> int:
  """Recursively counts 'Present' entries in a list of attendance statuses."""
  if not records:
    return 0
  head_count = 1 if records[0] == "Present" else 0
  return head_count + count_present_recursive(records[1:])


class Person:

  def __init__(self, person_id: str, name: str):
    self._person_id = person_id
    self._name = name.strip().title()

  @property
  def name(self) -> str:
    return self._name

  def get_details(self) -> str:
    return f"ID: {self._person_id} | Name: {self._name}"


class Student(Person):

  def __init__(self, roll_no: str, name: str):
    validated_roll = validate_roll_no(roll_no)
    super().__init__(validated_roll, name)
    self.roll_no = validated_roll
    self.attendance = {}

  def mark_attendance(self, subject: str, status: str):
    if status not in VALID_STATUSES:
      raise ValueError(f"Status must be one of {VALID_STATUSES}")
    self.attendance.setdefault(subject, []).append(status)

  def get_overall_percentage(self) -> float:
    all_records = [
        status for records in self.attendance.values() for status in records
    ]
    if not all_records:
      return 0.0
    present_days = count_present_recursive(all_records)
    return round((present_days / len(all_records)) * 100, 2)

  def get_details(self) -> str:
    pct = self.get_overall_percentage()
    return (
        f"[Student] {self.roll_no} - {self._name} | Overall Attendance: {pct}%"
    )


class Faculty(Person):

  def __init__(self, emp_id: str, name: str, subject: str):
    super().__init__(emp_id, name)
    self.subject = subject

  def get_details(self) -> str:
    return (
        f"[Faculty] {self._person_id} - Prof. {self._name} | Subject:"
        f" {self.subject}"
    )


class Course:

  def __init__(self, course_name: str):
    self.course_name = course_name
    self.enrolled_rolls = set()

  def enroll(self, roll_no: str):
    self.enrolled_rolls.add(validate_roll_no(roll_no))