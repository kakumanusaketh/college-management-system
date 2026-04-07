"""
Faculty routes — login, dashboard, attendance marking, analytics, announcements,
                 marks entry, and assignment management.
"""
import os
from flask import (Blueprint, render_template, request, redirect,
                   url_for, session, flash, send_file, current_app)
from werkzeug.utils import secure_filename
from models import get_db
from datetime import date, datetime

faculty_bp = Blueprint("faculty", __name__, url_prefix="/faculty")


def faculty_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get("role") != "faculty":
            flash("Please log in as faculty.", "warning")
            return redirect(url_for("faculty.login"))
        return f(*args, **kwargs)
    return decorated


# ── Auth ─────────────────────────────────────────────────
@faculty_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        db = get_db()
        fac = db.execute(
            "SELECT * FROM faculty WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()
        db.close()
        if fac:
            session["faculty_id"] = fac["id"]
            session["faculty_user"] = fac["username"]
            session["faculty_name"] = fac["name"]
            session["role"] = "faculty"
            flash(f"Welcome, {fac['name']}!", "success")
            return redirect(url_for("faculty.dashboard"))
        flash("Invalid credentials.", "danger")
    return render_template("faculty/login.html")


@faculty_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))


# ── Dashboard ────────────────────────────────────────────
@faculty_bp.route("/dashboard")
@faculty_required
def dashboard():
    fid = session["faculty_id"]
    db = get_db()
    courses = db.execute(
        "SELECT id, name, semester, academic_year FROM courses WHERE faculty_id = ?",
        (fid,)
    ).fetchall()

    course_data = []
    total_students = 0
    for c in courses:
        cnt = db.execute(
            "SELECT COUNT(*) AS c FROM registrations WHERE course_id = ?",
            (c["id"],)
        ).fetchone()["c"]
        total_students += cnt
        course_data.append({
            "id": c["id"], "name": c["name"],
            "semester": c["semester"], "academic_year": c["academic_year"],
            "student_count": cnt
        })

    announcements = db.execute(
        "SELECT * FROM announcements WHERE created_by = ? ORDER BY date DESC LIMIT 5",
        (session["faculty_name"],)
    ).fetchall()

    db.close()
    return render_template("faculty/dashboard.html",
                           name=session["faculty_name"],
                           courses=course_data,
                           total_courses=len(course_data),
                           total_students=total_students,
                           announcements=announcements)


# ── Attendance ───────────────────────────────────────────
@faculty_bp.route("/attendance", methods=["GET"])
@faculty_required
def attendance():
    fid = session["faculty_id"]
    db = get_db()
    courses = db.execute(
        "SELECT id, name FROM courses WHERE faculty_id = ?", (fid,)
    ).fetchall()

    selected_course = request.args.get("course_id", type=int)
    selected_date   = request.args.get("date", "")
    students = []
    already_marked = False

    if selected_course and selected_date:
        students = db.execute("""
            SELECT s.id, s.name, s.username
            FROM students s
            JOIN registrations r ON r.student_id = s.id
            WHERE r.course_id = ?
            ORDER BY s.name
        """, (selected_course,)).fetchall()

        existing = db.execute(
            "SELECT COUNT(*) AS c FROM attendance WHERE course_id = ? AND date = ?",
            (selected_course, selected_date)
        ).fetchone()["c"]
        already_marked = existing > 0

    db.close()
    return render_template("faculty/attendance.html",
                           courses=courses, students=students,
                           selected_course=selected_course,
                           selected_date=selected_date,
                           already_marked=already_marked)


@faculty_bp.route("/mark_attendance", methods=["POST"])
@faculty_required
def mark_attendance():
    course_id  = request.form["course_id"]
    att_date   = request.form["date"]
    present_ids = request.form.getlist("present")

    db = get_db()
    all_students = db.execute(
        "SELECT student_id FROM registrations WHERE course_id = ?",
        (course_id,)
    ).fetchall()

    for row in all_students:
        sid = str(row["student_id"])
        status = "Present" if sid in present_ids else "Absent"
        db.execute("""
            INSERT INTO attendance (student_id, course_id, date, status)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(student_id, course_id, date)
            DO UPDATE SET status = excluded.status
        """, (sid, course_id, att_date, status))

    db.commit()
    db.close()
    flash("Attendance saved successfully!", "success")
    return redirect(url_for("faculty.attendance", course_id=course_id, date=att_date))


# ── Analytics ────────────────────────────────────────────
@faculty_bp.route("/analytics")
@faculty_required
def analytics():
    fid = session["faculty_id"]
    db = get_db()
    courses = db.execute(
        "SELECT id, name FROM courses WHERE faculty_id = ?", (fid,)
    ).fetchall()

    selected_course = request.args.get("course_id", type=int)
    stats = []

    if selected_course:
        stats = db.execute("""
            SELECT s.id, s.name, s.username,
                   COUNT(a.id) AS total_classes,
                   SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present
            FROM registrations r
            JOIN students s ON s.id = r.student_id
            LEFT JOIN attendance a ON a.student_id = s.id AND a.course_id = r.course_id
            WHERE r.course_id = ?
            GROUP BY s.id
            ORDER BY s.name
        """, (selected_course,)).fetchall()

    db.close()

    analytics_data = []
    for row in stats:
        total = row["total_classes"] or 0
        present = row["present"] or 0
        pct = round((present / total) * 100, 1) if total > 0 else 0
        analytics_data.append({
            "id": row["id"], "name": row["name"],
            "username": row["username"],
            "total": total, "present": present, "pct": pct
        })

    return render_template("faculty/analytics.html",
                           courses=courses,
                           selected_course=selected_course,
                           analytics=analytics_data)


# ── Announcements ────────────────────────────────────────
@faculty_bp.route("/announcements")
@faculty_required
def announcements():
    db = get_db()
    items = db.execute(
        "SELECT * FROM announcements ORDER BY date DESC"
    ).fetchall()
    db.close()
    return render_template("faculty/announcements.html", announcements=items)


@faculty_bp.route("/announcements/add", methods=["GET", "POST"])
@faculty_required
def announcements_add():
    if request.method == "POST":
        db = get_db()
        try:
            db.execute(
                "INSERT INTO announcements (title, content, created_by, date) VALUES (?, ?, ?, ?)",
                (request.form["title"], request.form["content"],
                 session["faculty_name"], date.today().isoformat())
            )
            db.commit()
            flash("Announcement posted!", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("faculty.announcements"))
    return render_template("faculty/announcement_form.html")


# ══════════════════════════════════════════════════════════
#  MARKS MODULE
# ══════════════════════════════════════════════════════════
EXAM_TYPES = ["CAT1", "CAT2", "CAT3", "Mid-Sem", "End-Sem", "Assignment", "Lab"]


@faculty_bp.route("/marks", methods=["GET"])
@faculty_required
def marks():
    fid = session["faculty_id"]
    db = get_db()
    courses = db.execute(
        "SELECT id, name FROM courses WHERE faculty_id = ?", (fid,)
    ).fetchall()

    selected_course = request.args.get("course_id", type=int)
    selected_exam   = request.args.get("exam_type", "")
    students = []
    existing_marks = {}

    if selected_course and selected_exam:
        students = db.execute("""
            SELECT s.id, s.name, s.username
            FROM students s
            JOIN registrations r ON r.student_id = s.id
            WHERE r.course_id = ?
            ORDER BY s.name
        """, (selected_course,)).fetchall()

        rows = db.execute(
            "SELECT student_id, scored_marks, max_marks, weightage "
            "FROM marks WHERE course_id = ? AND exam_type = ?",
            (selected_course, selected_exam)
        ).fetchall()
        for r in rows:
            existing_marks[r["student_id"]] = {
                "scored": r["scored_marks"],
                "max": r["max_marks"],
                "weightage": r["weightage"]
            }

    db.close()
    return render_template("faculty/marks.html",
                           courses=courses, exam_types=EXAM_TYPES,
                           students=students,
                           selected_course=selected_course,
                           selected_exam=selected_exam,
                           existing_marks=existing_marks)


@faculty_bp.route("/marks/save", methods=["POST"])
@faculty_required
def marks_save():
    course_id = request.form["course_id"]
    exam_type = request.form["exam_type"]
    max_marks = float(request.form.get("max_marks", 100))
    weightage = float(request.form.get("weightage", 1.0))

    db = get_db()
    student_ids = request.form.getlist("student_id")
    for sid in student_ids:
        scored = request.form.get(f"scored_{sid}", 0, type=float)
        db.execute("""
            INSERT INTO marks (student_id, course_id, exam_type, max_marks, scored_marks, weightage)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(student_id, course_id, exam_type)
            DO UPDATE SET scored_marks = excluded.scored_marks,
                          max_marks    = excluded.max_marks,
                          weightage    = excluded.weightage
        """, (sid, course_id, exam_type, max_marks, scored, weightage))

    db.commit()
    db.close()
    flash("Marks saved successfully!", "success")
    return redirect(url_for("faculty.marks", course_id=course_id, exam_type=exam_type))


# ══════════════════════════════════════════════════════════
#  ASSIGNMENTS MODULE
# ══════════════════════════════════════════════════════════
ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}


@faculty_bp.route("/assignments")
@faculty_required
def assignments():
    fid = session["faculty_id"]
    db = get_db()
    items = db.execute("""
        SELECT a.*, c.name AS course_name,
               (SELECT COUNT(*) FROM submissions WHERE assignment_id = a.id) AS sub_count
        FROM assignments a
        JOIN courses c ON c.id = a.course_id
        WHERE c.faculty_id = ?
        ORDER BY a.due_date DESC
    """, (fid,)).fetchall()
    db.close()
    return render_template("faculty/assignments.html", assignments=items)


@faculty_bp.route("/assignments/add", methods=["GET", "POST"])
@faculty_required
def assignments_add():
    fid = session["faculty_id"]
    db = get_db()
    if request.method == "POST":
        try:
            db.execute(
                "INSERT INTO assignments (course_id, title, description, due_date, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (request.form["course_id"], request.form["title"],
                 request.form.get("description", ""), request.form["due_date"],
                 datetime.now().isoformat())
            )
            db.commit()
            flash("Assignment created!", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("faculty.assignments"))

    courses = db.execute(
        "SELECT id, name FROM courses WHERE faculty_id = ?", (fid,)
    ).fetchall()
    db.close()
    return render_template("faculty/assignment_form.html", courses=courses)


@faculty_bp.route("/assignments/<int:aid>/submissions")
@faculty_required
def assignment_submissions(aid):
    db = get_db()
    assignment = db.execute(
        "SELECT a.*, c.name AS course_name FROM assignments a "
        "JOIN courses c ON c.id = a.course_id WHERE a.id = ?", (aid,)
    ).fetchone()
    subs = db.execute("""
        SELECT sub.*, s.name AS student_name, s.username
        FROM submissions sub
        JOIN students s ON s.id = sub.student_id
        WHERE sub.assignment_id = ?
        ORDER BY sub.submitted_at DESC
    """, (aid,)).fetchall()
    db.close()
    return render_template("faculty/submissions.html",
                           assignment=assignment, submissions=subs)


@faculty_bp.route("/download/<int:sub_id>")
@faculty_required
def download_submission(sub_id):
    db = get_db()
    sub = db.execute("SELECT file_path FROM submissions WHERE id = ?", (sub_id,)).fetchone()
    db.close()
    if sub:
        filepath = os.path.join(current_app.config["UPLOAD_FOLDER"], sub["file_path"])
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
    flash("File not found.", "danger")
    return redirect(request.referrer or url_for("faculty.assignments"))


# ══════════════════════════════════════════════════════════
#  LIBRARY MODULE
# ══════════════════════════════════════════════════════════
@faculty_bp.route("/library")
@faculty_required
def library():
    fid = session["faculty_id"]
    db = get_db()
    books = db.execute("SELECT * FROM books ORDER BY title").fetchall()
    borrowed = db.execute("""
        SELECT b.*, bk.title, bk.author 
        FROM borrow b
        JOIN books bk ON bk.id = b.book_id
        WHERE b.user_id = ? AND b.role = 'faculty' AND b.status = 'Borrowed'
    """, (fid,)).fetchall()
    
    borrowed_book_ids = [b["book_id"] for b in borrowed]
    db.close()
    return render_template("faculty/library.html", books=books, borrowed=borrowed, borrowed_book_ids=borrowed_book_ids)


@faculty_bp.route("/library/borrow/<int:book_id>", methods=["POST"])
@faculty_required
def borrow_book(book_id):
    fid = session["faculty_id"]
    db = get_db()
    
    book = db.execute("SELECT available_copies FROM books WHERE id = ?", (book_id,)).fetchone()
    if book and book["available_copies"] > 0:
        db.execute("UPDATE books SET available_copies = available_copies - 1 WHERE id = ?", (book_id,))
        db.execute("INSERT INTO borrow (user_id, role, book_id) VALUES (?, 'faculty', ?)", (fid, book_id))
        db.commit()
        flash("Book borrowed successfully.", "success")
    else:
        flash("Book is currently unavailable.", "danger")
        
    db.close()
    return redirect(url_for("faculty.library"))


@faculty_bp.route("/library/return/<int:borrow_id>", methods=["POST"])
@faculty_required
def return_book(borrow_id):
    fid = session["faculty_id"]
    db = get_db()
    
    borrow_record = db.execute("SELECT * FROM borrow WHERE id = ? AND user_id = ? AND role = 'faculty' AND status = 'Borrowed'", (borrow_id, fid)).fetchone()
    
    if borrow_record:
        book_id = borrow_record["book_id"]
        db.execute("UPDATE books SET available_copies = available_copies + 1 WHERE id = ?", (book_id,))
        db.execute("UPDATE borrow SET status = 'Returned', return_date = date('now') WHERE id = ?", (borrow_id,))
        db.commit()
        flash("Book returned successfully.", "success")
    else:
        flash("Invalid return request.", "danger")
        
    db.close()
    return redirect(url_for("faculty.library"))
