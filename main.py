from analysis import run_analysis
from models import Course, Faculty, InvalidRollNumberError, VALID_STATUSES
from storage import (
    append_attendance_record,
    get_defaulters,
    get_sorted_students,
    load_students_from_csv,
)


def main():
  faculty = Faculty("FAC101", "Dr. Sharma", "Python")
  course = Course("CSE101 - Python")

  while True:
    print("\n" + "=" * 45)
    print("      SMART ATTENDANCE TRACKER (CSE101)")
    print("=" * 45)
    print(f"Course Coordinator: {faculty.get_details()}")
    print("1. View All Students & Attendance %")
    print("2. Mark Daily Attendance")
    print("3. View Defaulter List (< 75%)")
    print("4. Run Pandas Analysis & Generate Charts")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == "1":
      students = load_students_from_csv()
      if not students:
        print("No records found. Run generate_data.py first!")
        continue
      print("\n--- Student Attendance Summary (Lowest to Highest) ---")
      for stu in get_sorted_students(students):
        course.enroll(stu.roll_no)
        print(stu.get_details())

    elif choice == "2":
      try:
        date = input("Enter Date (YYYY-MM-DD): ").strip()
        roll = input("Enter Roll No (e.g., 2026CSE01): ").strip().upper()
        name = input("Enter Student Name: ").strip()
        subject = input(
            "Enter Subject (Python / Linear Algebra / Engineering Physics): "
        ).strip()
        status = input(f"Enter Status {VALID_STATUSES}: ").strip().title()

        if status not in VALID_STATUSES:
          print(f"Invalid status! Must be {VALID_STATUSES}.")
          continue

        append_attendance_record(date, roll, name, subject, status)
        print(f"Attendance saved for {roll} on {date}.")

      except InvalidRollNumberError as e:
        print(f"Validation Error: {e}")

    elif choice == "3":
      students = load_students_from_csv()
      defaulters = get_defaulters(students)
      print("\n--- Defaulter List (Below 75%) ---")
      if not defaulters:
        print("No defaulters found!")
      else:
        for d in defaulters:
          print(d.get_details())

    elif choice == "4":
      run_analysis()

    elif choice == "5":
      print("Exiting Smart Attendance Tracker. Goodbye!")
      break

    else:
      print("Invalid option. Please enter a number between 1 and 5.")


if __name__ == "__main__":
  main()