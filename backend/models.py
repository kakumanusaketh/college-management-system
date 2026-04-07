"""
Database helpers — SQLite schema, connection management.
"""
import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "college.db")


def get_db():
    """Return a new DB connection (row_factory = sqlite3.Row)."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create all tables if they don't already exist."""
    conn = get_db()
    cur = conn.cursor()

    cur.executescript("""
        CREATE TABLE IF NOT EXISTS admins (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT    NOT NULL UNIQUE,
            password TEXT    NOT NULL
        );

        CREATE TABLE IF NOT EXISTS students (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT    NOT NULL,
            email    TEXT    NOT NULL UNIQUE,
            username TEXT    NOT NULL UNIQUE,
            age      INTEGER,
            mobile   TEXT,
            address  TEXT,
            password TEXT    NOT NULL
        );

        CREATE TABLE IF NOT EXISTS faculty (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT    NOT NULL,
            email    TEXT    NOT NULL UNIQUE,
            username TEXT    NOT NULL UNIQUE,
            age      INTEGER,
            mobile   TEXT,
            address  TEXT,
            password TEXT    NOT NULL
        );

        CREATE TABLE IF NOT EXISTS courses (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            faculty_id    INTEGER,
            semester      INTEGER,
            academic_year TEXT,
            FOREIGN KEY (faculty_id) REFERENCES faculty(id) ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS registrations (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id  INTEGER NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
            FOREIGN KEY (course_id)  REFERENCES courses(id) ON DELETE CASCADE,
            UNIQUE(student_id, course_id)
        );

        CREATE TABLE IF NOT EXISTS attendance (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id  INTEGER NOT NULL,
            date       TEXT    NOT NULL,
            status     TEXT    NOT NULL CHECK(status IN ('Present','Absent')),
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
            FOREIGN KEY (course_id)  REFERENCES courses(id) ON DELETE CASCADE,
            UNIQUE(student_id, course_id, date)
        );

        CREATE TABLE IF NOT EXISTS announcements (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            title      TEXT    NOT NULL,
            content    TEXT    NOT NULL,
            created_by TEXT    NOT NULL,
            date       TEXT    NOT NULL DEFAULT (date('now'))
        );

        CREATE TABLE IF NOT EXISTS marks (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id   INTEGER NOT NULL,
            course_id    INTEGER NOT NULL,
            exam_type    TEXT    NOT NULL,
            max_marks    REAL    NOT NULL DEFAULT 100,
            scored_marks REAL    NOT NULL DEFAULT 0,
            weightage    REAL    NOT NULL DEFAULT 1.0,
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
            FOREIGN KEY (course_id)  REFERENCES courses(id)  ON DELETE CASCADE,
            UNIQUE(student_id, course_id, exam_type)
        );

        CREATE TABLE IF NOT EXISTS assignments (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id   INTEGER NOT NULL,
            title       TEXT    NOT NULL,
            description TEXT,
            due_date    TEXT    NOT NULL,
            created_at  TEXT    NOT NULL DEFAULT (datetime('now')),
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS submissions (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            assignment_id INTEGER NOT NULL,
            student_id    INTEGER NOT NULL,
            file_path     TEXT    NOT NULL,
            submitted_at  TEXT    NOT NULL DEFAULT (datetime('now')),
            FOREIGN KEY (assignment_id) REFERENCES assignments(id) ON DELETE CASCADE,
            FOREIGN KEY (student_id)    REFERENCES students(id)    ON DELETE CASCADE,
            UNIQUE(assignment_id, student_id)
        );

        CREATE TABLE IF NOT EXISTS fees (
            student_id     INTEGER PRIMARY KEY,
            total_fee      REAL    NOT NULL DEFAULT 0,
            paid_amount    REAL    NOT NULL DEFAULT 0,
            pending_amount REAL    NOT NULL DEFAULT 0,
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS payments (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id     INTEGER NOT NULL,
            amount         REAL    NOT NULL,
            payment_method TEXT    NOT NULL,
            description    TEXT,
            payment_date   TEXT    NOT NULL DEFAULT (datetime('now')),
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS books (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            title            TEXT    NOT NULL,
            author           TEXT    NOT NULL,
            total_copies     INTEGER NOT NULL DEFAULT 1,
            available_copies INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS borrow (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            role        TEXT    NOT NULL,
            book_id     INTEGER NOT NULL,
            borrow_date TEXT    NOT NULL DEFAULT (date('now')),
            return_date TEXT,
            status      TEXT    NOT NULL DEFAULT 'Borrowed',
            FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
        );
    """)

    conn.commit()
    conn.close()
