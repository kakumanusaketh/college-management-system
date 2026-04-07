"""
SQLite setup: single file DB, simple schema for attendance, marks, assignments, timetable, students, faculty, courses, semesters, and registrations.
"""
import datetime
import os
import random
import sqlite3

# Store DB next to backend root (same folder as app.py)
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cms.sqlite")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _random_phone():
    return "+1" + "".join(str(random.randint(0, 9)) for _ in range(10))


def _seed_data(conn):
    cur = conn.cursor()

    # Seed faculty
    cur.execute("SELECT COUNT(*) AS c FROM faculty")
    if cur.fetchone()["c"] == 0:
        faculty_rows = [
            ("Dr. Alice Johnson", "alice.johnson@college.edu", "alicej", 42, "+1-555-0123", "123 Elm Street", "faculty123"),
            ("Dr. Bob Martin", "bob.martin@college.edu", "bobm", 38, "+1-555-0456", "456 Oak Avenue", "faculty234"),
            ("Dr. Carol Singh", "carol.singh@college.edu", "carols", 45, "+1-555-0789", "789 Pine Lane", "faculty345"),
        ]
        cur.executemany(
            """
            INSERT INTO faculty (name, email, username, age, mobile, address, password)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            faculty_rows,
        )

    # Seed students
    cur.execute("SELECT COUNT(*) AS c FROM students")
    if cur.fetchone()["c"] == 0:
        student_rows = [
            ("Alex Student", "alex.student@college.edu", "alexs", 20, "+1-555-1010", "100 Campus Drive", "student123"),
            ("Maya Patel", "maya.patel@college.edu", "mayap", 21, "+1-555-1111", "200 Campus Drive", "student234"),
            ("John Doe", "john.doe@college.edu", "johnd", 19, "+1-555-1212", "300 Campus Drive", "student345"),
        ]
        cur.executemany(
            """
            INSERT INTO students (name, email, username, age, mobile, address, password)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            student_rows,
        )

    # Seed courses
    cur.execute("SELECT COUNT(*) AS c FROM courses")
    if cur.fetchone()["c"] == 0:
        cur.execute("SELECT id FROM faculty ORDER BY id")
        faculty_ids = [row["id"] for row in cur.fetchall()]
        course_rows = [
            ("CS101", "Introduction to Computer Science", faculty_ids[0] if faculty_ids else None),
            ("MA201", "Discrete Mathematics", faculty_ids[1] if len(faculty_ids) > 1 else None),
            ("PH301", "Database Systems", faculty_ids[2] if len(faculty_ids) > 2 else None),
        ]
        cur.executemany(
            """
            INSERT INTO courses (course_id, name, faculty_id)
            VALUES (?, ?, ?)
            """,
            course_rows,
        )

    # Seed semesters (this year onwards)
    cur.execute("SELECT COUNT(*) AS c FROM semesters")
    if cur.fetchone()["c"] == 0:
        now = datetime.date.today()
        year = now.year
        semesters = []
        for offset in range(0, 2):
            y = year + offset
            semesters.append(("Fall", y, f"{y}-{y+1}"))
            semesters.append(("Winter", y, f"{y}-{y+1}"))
        cur.executemany(
            """
            INSERT INTO semesters (term, year, academic_year)
            VALUES (?, ?, ?)
            """,
            semesters,
        )

    # Seed registrations (student-course link)
    cur.execute("SELECT COUNT(*) AS c FROM student_registrations")
    if cur.fetchone()["c"] == 0:
        # register first student to CS101 in first semester
        cur.execute("SELECT id FROM students WHERE username = ?", ("alexs",))
        student_alex = cur.fetchone()
        cur.execute("SELECT id FROM courses WHERE course_id = ?", ("CS101",))
        course_cs101 = cur.fetchone()
        cur.execute("SELECT id FROM semesters ORDER BY year ASC, term ASC LIMIT 1")
        semester_first = cur.fetchone()
        if student_alex and course_cs101 and semester_first:
            cur.execute(
                "INSERT INTO student_registrations (student_id, course_id, semester_id, registered_at) VALUES (?, ?, ?, ?)",
                (student_alex["id"], course_cs101["id"], semester_first["id"], datetime.datetime.utcnow().isoformat()),
            )

    conn.commit()


def init_db():
    """Create tables and seed sample data."""
    conn = get_db()
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course TEXT NOT NULL,
            student_username TEXT NOT NULL,
            status TEXT NOT NULL,
            date TEXT NOT NULL,
            marked_by TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS marks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course TEXT NOT NULL,
            student_username TEXT NOT NULL,
            score REAL NOT NULL,
            max_score REAL NOT NULL DEFAULT 100,
            marked_by TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            course TEXT NOT NULL,
            due_date TEXT NOT NULL,
            description TEXT,
            created_by TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT NOT NULL,
            time_slot TEXT NOT NULL,
            course TEXT NOT NULL,
            room TEXT NOT NULL,
            faculty_username TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            username TEXT NOT NULL UNIQUE,
            age INTEGER,
            mobile TEXT,
            address TEXT,
            password TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS faculty (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            username TEXT NOT NULL UNIQUE,
            age INTEGER,
            mobile TEXT,
            address TEXT,
            password TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            faculty_id INTEGER,
            FOREIGN KEY (faculty_id) REFERENCES faculty(id)
        );

        CREATE TABLE IF NOT EXISTS semesters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            term TEXT NOT NULL CHECK(term IN ('Fall', 'Winter')),
            year INTEGER NOT NULL,
            academic_year TEXT NOT NULL,
            UNIQUE(term, year)
        );

        CREATE TABLE IF NOT EXISTS student_registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            semester_id INTEGER NOT NULL,
            registered_at TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students(id),
            FOREIGN KEY (course_id) REFERENCES courses(id),
            FOREIGN KEY (semester_id) REFERENCES semesters(id),
            UNIQUE(student_id, course_id, semester_id)
        );

        CREATE TABLE IF NOT EXISTS announcements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            target TEXT NOT NULL CHECK(target IN ('students', 'faculty', 'both')),
            created_at TEXT NOT NULL
        );
        """
    )

    # seed seeds
    random.seed(123)
    _seed_data(conn)

    cur.execute("SELECT COUNT(*) AS c FROM timetable")
    if cur.fetchone()["c"] == 0:
        samples = [
            ("Monday", "09:00-10:00", "CS101", "A-101", "alicej"),
            ("Monday", "10:00-11:00", "MA201", "B-202", "bobm"),
            ("Wednesday", "09:00-10:00", "PH301", "Lab-1", "carols"),
        ]
        cur.executemany(
            """
            INSERT INTO timetable (day, time_slot, course, room, faculty_username)
            VALUES (?, ?, ?, ?, ?)
            """,
            samples,
        )

    conn.commit()
    conn.close()
