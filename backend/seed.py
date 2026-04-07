"""
Seed script — populates the database with sample data.
Run:  python seed.py
"""
from models import get_db, init_db


def seed():
    init_db()
    db = get_db()
    cur = db.cursor()

    # ── Admin ────────────────────────────────────────────
    cur.execute("DELETE FROM admins")
    cur.execute("INSERT INTO admins (username, password) VALUES (?, ?)",
                ("admin", "admin123"))

    # ── Clear dependent tables first ─────────────────────
    cur.execute("DELETE FROM borrow")
    cur.execute("DELETE FROM payments")
    cur.execute("DELETE FROM fees")
    cur.execute("DELETE FROM books")
    cur.execute("DELETE FROM attendance")
    cur.execute("DELETE FROM submissions")
    cur.execute("DELETE FROM assignments")
    cur.execute("DELETE FROM marks")
    cur.execute("DELETE FROM registrations")
    cur.execute("DELETE FROM announcements")
    cur.execute("DELETE FROM courses")
    cur.execute("DELETE FROM faculty")
    cur.execute("DELETE FROM students")

    # ── Faculty ──────────────────────────────────────────
    faculty = [
        ("Dr. Ramesh Kumar",  "ramesh@college.edu",  "ramesh",  45, "9876543210", "Hyderabad", "faculty123"),
        ("Dr. Priya Sharma",  "priya@college.edu",   "priya",   38, "9876543211", "Hyderabad", "faculty123"),
        ("Dr. Suresh Reddy",  "suresh@college.edu",  "suresh",  50, "9876543212", "Hyderabad", "faculty123"),
    ]
    cur.executemany(
        "INSERT INTO faculty (name, email, username, age, mobile, address, password) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)", faculty
    )

    # ── Students ─────────────────────────────────────────
    students = [
        ("Aarav Patel",    "aarav@student.edu",    "aarav",    20, "9000000001", "Hyderabad",  "student123"),
        ("Ananya Singh",   "ananya@student.edu",   "ananya",   21, "9000000002", "Warangal",   "student123"),
        ("Vikram Raj",     "vikram@student.edu",   "vikram",   20, "9000000003", "Vizag",      "student123"),
        ("Sneha Reddy",    "sneha@student.edu",    "sneha",    22, "9000000004", "Hyderabad",  "student123"),
        ("Rahul Verma",    "rahul@student.edu",    "rahul",    21, "9000000005", "Vijayawada", "student123"),
        ("Divya Menon",    "divya@student.edu",    "divya",    20, "9000000006", "Kurnool",    "student123"),
        ("Karthik Nair",   "karthik@student.edu",  "karthik",  22, "9000000007", "Hyderabad",  "student123"),
        ("Meera Joshi",    "meera@student.edu",    "meera",    21, "9000000008", "Tirupati",   "student123"),
    ]
    cur.executemany(
        "INSERT INTO students (name, email, username, age, mobile, address, password) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)", students
    )

    # ── Courses ──────────────────────────────────────────
    courses = [
        ("Data Structures",          1, 3, "2025-26"),
        ("Database Management",      1, 4, "2025-26"),
        ("Operating Systems",        2, 3, "2025-26"),
        ("Software Engineering",     3, 4, "2025-26"),
        ("Computer Networks",        2, 5, "2025-26"),
        ("Web Technologies",         3, 5, "2025-26"),
    ]
    cur.executemany(
        "INSERT INTO courses (name, faculty_id, semester, academic_year) "
        "VALUES (?, ?, ?, ?)", courses
    )

    # ── Registrations ────────────────────────────────────
    for sid in range(1, 9):
        cur.execute("INSERT INTO registrations (student_id, course_id) VALUES (?, ?)", (sid, 1))
        cur.execute("INSERT INTO registrations (student_id, course_id) VALUES (?, ?)", (sid, 2))
    for sid in range(1, 5):
        cur.execute("INSERT INTO registrations (student_id, course_id) VALUES (?, ?)", (sid, 3))
    for sid in range(5, 9):
        cur.execute("INSERT INTO registrations (student_id, course_id) VALUES (?, ?)", (sid, 4))

    announcements = [
        ("Mid-Semester Exams Schedule",
         "Mid-semester examinations will be held from April 20-25, 2026. Please check the timetable on the notice board.",
         "Dr. Ramesh Kumar", "2026-04-01"),
        ("Project Submission Deadline",
         "All Software Engineering project reports must be submitted by April 15, 2026. Late submissions will not be accepted.",
         "Dr. Suresh Reddy", "2026-04-03"),
        ("Workshop on Cloud Computing",
         "A two-day workshop on Cloud Computing and DevOps will be held on April 12-13 in the seminar hall. All students are welcome.",
         "Dr. Priya Sharma", "2026-04-05"),
    ]
    cur.executemany(
        "INSERT INTO announcements (title, content, created_by, date) VALUES (?, ?, ?, ?)",
        announcements
    )

    # ── Fees ─────────────────────────────────────────────
    # Standard fee for all students: 50,000. Give random paid amounts.
    for sid in range(1, 9):
        paid = 50000 if sid % 2 == 0 else 25000
        pending = 50000 - paid
        cur.execute("INSERT INTO fees (student_id, total_fee, paid_amount, pending_amount) VALUES (?, ?, ?, ?)",
                    (sid, 50000, paid, pending))
        if paid > 0:
            cur.execute("INSERT INTO payments (student_id, amount, payment_method, description, payment_date) VALUES (?, ?, ?, ?, datetime('now'))",
                        (sid, paid, "Bank Transfer", "Initial payment"))

    # ── Books ────────────────────────────────────────────
    books = [
        ("Introduction to Algorithms", "Thomas H. Cormen", 5, 5),
        ("Database System Concepts", "Abraham Silberschatz", 4, 4),
        ("Operating System Concepts", "Abraham Silberschatz", 3, 3),
        ("Computer Networks", "Andrew S. Tanenbaum", 6, 6),
        ("Design Patterns", "Erich Gamma", 2, 2)
    ]
    cur.executemany(
        "INSERT INTO books (title, author, total_copies, available_copies) VALUES (?, ?, ?, ?)",
        books
    )

    db.commit()
    db.close()
    print("Database seeded successfully.")


if __name__ == "__main__":
    seed()
