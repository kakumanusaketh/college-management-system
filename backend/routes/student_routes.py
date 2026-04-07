"""
Student routes — login, dashboard, course registration, attendance, announcements,
                 marks, and assignment submissions.
"""
import os
from flask import (Blueprint, render_template, request, redirect,
                   url_for, session, flash, current_app)
from werkzeug.utils import secure_filename
from models import get_db
from datetime import datetime

student_bp = Blueprint("student", __name__, url_prefix="/student")


def student_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get("role") != "student":
            flash("Please log in as student.", "warning")
            return redirect(url_for("student.login"))
        return f(*args, **kwargs)
    return decorated


# ── Auth ─────────────────────────────────────────────────
@student_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        db = get_db()
        stu = db.execute(
            "SELECT * FROM students WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()
        db.close()
        if stu:
            session["student_id"] = stu["id"]
            session["student_user"] = stu["username"]
            session["student_name"] = stu["name"]
            session["role"] = "student"
            flash(f"Welcome, {stu['name']}!", "success")
            return redirect(url_for("student.dashboard"))
        flash("Invalid credentials.", "danger")
    return render_template("student/login.html")


@student_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))


# ── Dashboard ────────────────────────────────────────────
@student_bp.route("/dashboard")
@student_required
def dashboard():
    sid = session["student_id"]
    db = get_db()

    # Enrolled courses with attendance %
    courses = db.execute("""
        SELECT c.id, c.name, c.semester, c.academic_year, f.name AS faculty_name,
               COUNT(a.id) AS total_classes,
               SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present
        FROM registrations r
        JOIN courses c ON c.id = r.course_id
        LEFT JOIN faculty f ON f.id = c.faculty_id
        LEFT JOIN attendance a ON a.student_id = r.student_id AND a.course_id = r.course_id
        WHERE r.student_id = ?
        GROUP BY c.id
    """, (sid,)).fetchall()

    total_registered = len(courses)

    announcements = db.execute(
        "SELECT * FROM announcements ORDER BY date DESC LIMIT 3"
    ).fetchall()
    db.close()

    course_data = []
    for c in courses:
        total = c["total_classes"] or 0
        present = c["present"] or 0
        pct = round((present / total) * 100, 1) if total > 0 else 0
        course_data.append({
            "id": c["id"], "name": c["name"],
            "semester": c["semester"], "academic_year": c["academic_year"],
            "faculty_name": c["faculty_name"],
            "total": total, "present": present, "pct": pct
        })

    return render_template("student/dashboard.html",
                           name=session["student_name"],
                           courses=course_data,
                           total_registered=total_registered,
                           announcements=announcements)


# ── Available Courses ────────────────────────────────────
@student_bp.route("/courses")
@student_required
def available_courses():
    sid = session["student_id"]
    semester = request.args.get("semester", type=int)
    db = get_db()

    query = """
        SELECT c.id, c.name, c.semester, c.academic_year, f.name AS faculty_name,
               (SELECT COUNT(*) FROM registrations WHERE course_id = c.id) AS enrolled,
               (SELECT COUNT(*) FROM registrations WHERE course_id = c.id AND student_id = ?) AS is_registered
        FROM courses c
        LEFT JOIN faculty f ON f.id = c.faculty_id
    """
    params = [sid]
    if semester:
        query += " WHERE c.semester = ?"
        params.append(semester)
    query += " ORDER BY c.semester, c.name"

    courses = db.execute(query, params).fetchall()

    semesters = db.execute(
        "SELECT DISTINCT semester FROM courses ORDER BY semester"
    ).fetchall()
    db.close()

    return render_template("student/courses.html",
                           courses=courses, semesters=semesters,
                           selected_semester=semester)


# ── Register for Course ──────────────────────────────────
@student_bp.route("/register/<int:course_id>", methods=["POST"])
@student_required
def register_course(course_id):
    sid = session["student_id"]
    db = get_db()
    try:
        db.execute(
            "INSERT INTO registrations (student_id, course_id) VALUES (?, ?)",
            (sid, course_id)
        )
        db.commit()
        flash("Registered successfully!", "success")
    except Exception:
        flash("Already registered for this course.", "warning")
    finally:
        db.close()
    return redirect(url_for("student.available_courses"))


# ── Unregister ───────────────────────────────────────────
@student_bp.route("/unregister/<int:course_id>", methods=["POST"])
@student_required
def unregister_course(course_id):
    sid = session["student_id"]
    db = get_db()
    db.execute(
        "DELETE FROM registrations WHERE student_id = ? AND course_id = ?",
        (sid, course_id)
    )
    db.commit()
    db.close()
    flash("Course dropped.", "info")
    return redirect(url_for("student.my_courses"))


# ── My Courses ───────────────────────────────────────────
@student_bp.route("/my-courses")
@student_required
def my_courses():
    sid = session["student_id"]
    db = get_db()
    courses = db.execute("""
        SELECT c.id, c.name, c.semester, c.academic_year, f.name AS faculty_name,
               COUNT(a.id) AS total_classes,
               SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present
        FROM registrations r
        JOIN courses c ON c.id = r.course_id
        LEFT JOIN faculty f ON f.id = c.faculty_id
        LEFT JOIN attendance a ON a.student_id = r.student_id AND a.course_id = r.course_id
        WHERE r.student_id = ?
        GROUP BY c.id
        ORDER BY c.semester, c.name
    """, (sid,)).fetchall()
    db.close()

    course_data = []
    for c in courses:
        total = c["total_classes"] or 0
        present = c["present"] or 0
        pct = round((present / total) * 100, 1) if total > 0 else 0
        course_data.append({
            "id": c["id"], "name": c["name"],
            "semester": c["semester"], "academic_year": c["academic_year"],
            "faculty_name": c["faculty_name"],
            "total": total, "present": present, "pct": pct
        })

    return render_template("student/my_courses.html", courses=course_data)


# ── Announcements ────────────────────────────────────────
@student_bp.route("/announcements")
@student_required
def announcements():
    db = get_db()
    items = db.execute(
        "SELECT * FROM announcements ORDER BY date DESC"
    ).fetchall()
    db.close()
    return render_template("student/announcements.html", announcements=items)


# ══════════════════════════════════════════════════════════
#  ATTENDANCE VIEW
# ══════════════════════════════════════════════════════════
@student_bp.route("/attendance")
@student_required
def attendance():
    sid = session["student_id"]
    db = get_db()
    courses = db.execute("""
        SELECT c.id, c.name, c.semester, c.academic_year, f.name AS faculty_name,
               COUNT(a.id) AS total_classes,
               SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present
        FROM registrations r
        JOIN courses c ON c.id = r.course_id
        LEFT JOIN faculty f ON f.id = c.faculty_id
        LEFT JOIN attendance a ON a.student_id = r.student_id AND a.course_id = r.course_id
        WHERE r.student_id = ?
        GROUP BY c.id
        ORDER BY c.semester, c.name
    """, (sid,)).fetchall()
    db.close()

    course_data = []
    overall_present = 0
    overall_total = 0
    for c in courses:
        total = c["total_classes"] or 0
        present = c["present"] or 0
        overall_total += total
        overall_present += present
        pct = round((present / total) * 100, 1) if total > 0 else 0
        course_data.append({
            "name": c["name"], "semester": c["semester"],
            "academic_year": c["academic_year"],
            "faculty_name": c["faculty_name"],
            "total": total, "present": present, "pct": pct
        })

    overall_pct = round((overall_present / overall_total) * 100, 1) if overall_total > 0 else 0
    return render_template("student/attendance.html",
                           courses=course_data,
                           overall_pct=overall_pct,
                           overall_present=overall_present,
                           overall_total=overall_total)


# ══════════════════════════════════════════════════════════
#  MARKS VIEW
# ══════════════════════════════════════════════════════════
@student_bp.route("/marks")
@student_required
def student_marks():
    sid = session["student_id"]
    db = get_db()
    rows = db.execute("""
        SELECT m.exam_type, m.max_marks, m.scored_marks, m.weightage,
               c.name AS course_name, c.id AS course_id
        FROM marks m
        JOIN courses c ON c.id = m.course_id
        WHERE m.student_id = ?
        ORDER BY c.name, m.exam_type
    """, (sid,)).fetchall()
    db.close()

    # Group by course
    courses = {}
    for r in rows:
        cid = r["course_id"]
        if cid not in courses:
            courses[cid] = {
                "name": r["course_name"],
                "exams": [],
                "total_scored": 0,
                "total_max": 0,
                "weighted_total": 0,
                "weighted_max": 0
            }
        courses[cid]["exams"].append({
            "exam_type": r["exam_type"],
            "max_marks": r["max_marks"],
            "scored_marks": r["scored_marks"],
            "weightage": r["weightage"]
        })
        courses[cid]["total_scored"] += r["scored_marks"]
        courses[cid]["total_max"] += r["max_marks"]
        courses[cid]["weighted_total"] += r["scored_marks"] * r["weightage"]
        courses[cid]["weighted_max"] += r["max_marks"] * r["weightage"]

    return render_template("student/marks.html", courses=courses)


# ══════════════════════════════════════════════════════════
#  ASSIGNMENTS MODULE
# ══════════════════════════════════════════════════════════
ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@student_bp.route("/assignments")
@student_required
def student_assignments():
    sid = session["student_id"]
    db = get_db()
    assignments = db.execute("""
        SELECT a.*, c.name AS course_name,
               (SELECT sub.id FROM submissions sub
                WHERE sub.assignment_id = a.id AND sub.student_id = ?) AS submission_id,
               (SELECT sub.submitted_at FROM submissions sub
                WHERE sub.assignment_id = a.id AND sub.student_id = ?) AS submitted_at
        FROM assignments a
        JOIN courses c ON c.id = a.course_id
        JOIN registrations r ON r.course_id = c.id AND r.student_id = ?
        ORDER BY a.due_date DESC
    """, (sid, sid, sid)).fetchall()
    db.close()
    return render_template("student/assignments.html", assignments=assignments)


@student_bp.route("/assignments/<int:aid>/submit", methods=["POST"])
@student_required
def submit_assignment(aid):
    sid = session["student_id"]

    if "file" not in request.files:
        flash("No file selected.", "warning")
        return redirect(url_for("student.student_assignments"))

    file = request.files["file"]
    if file.filename == "":
        flash("No file selected.", "warning")
        return redirect(url_for("student.student_assignments"))

    if not allowed_file(file.filename):
        flash("Only PDF, DOC, and DOCX files are allowed.", "danger")
        return redirect(url_for("student.student_assignments"))

    # Build unique filename: student_<id>_assignment_<aid>_<filename>
    original = secure_filename(file.filename)
    filename = f"student_{sid}_assignment_{aid}_{original}"
    filepath = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    db = get_db()
    try:
        db.execute("""
            INSERT INTO submissions (assignment_id, student_id, file_path, submitted_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(assignment_id, student_id)
            DO UPDATE SET file_path = excluded.file_path, submitted_at = excluded.submitted_at
        """, (aid, sid, filename, datetime.now().isoformat()))
        db.commit()
        flash("Assignment submitted successfully!", "success")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    finally:
        db.close()

    return redirect(url_for("student.student_assignments"))


# ══════════════════════════════════════════════════════════
#  FEES MODULE
# ══════════════════════════════════════════════════════════
@student_bp.route("/fees")
@student_required
def student_fees():
    sid = session["student_id"]
    db = get_db()
    
    # get fee summary
    fee_summary = db.execute("SELECT * FROM fees WHERE student_id = ?", (sid,)).fetchone()
    if not fee_summary:
        # initialize dummy fee if missing
        db.execute("INSERT INTO fees (student_id, total_fee, paid_amount, pending_amount) VALUES (?, ?, ?, ?)",
                   (sid, 50000, 0, 50000))
        db.commit()
        fee_summary = db.execute("SELECT * FROM fees WHERE student_id = ?", (sid,)).fetchone()

    # get payments history
    payments = db.execute("SELECT * FROM payments WHERE student_id = ? ORDER BY payment_date DESC", (sid,)).fetchall()
    
    db.close()
    return render_template("student/fees.html", fee_summary=fee_summary, payments=payments)


@student_bp.route("/fees/pay", methods=["POST"])
@student_required
def pay_fee():
    sid = session["student_id"]
    amount = request.form.get("amount", type=float)
    method = request.form.get("payment_method")
    desc = request.form.get("description", "")

    if amount and amount > 0:
        db = get_db()
        try:
            # Verify pending amount
            fee = db.execute("SELECT * FROM fees WHERE student_id = ?", (sid,)).fetchone()
            if fee and fee["pending_amount"] >= amount:
                # Add payment entry
                db.execute("INSERT INTO payments (student_id, amount, payment_method, description) VALUES (?, ?, ?, ?)",
                           (sid, amount, method, desc))
                # Update fees
                db.execute("""
                    UPDATE fees 
                    SET paid_amount = paid_amount + ?, pending_amount = pending_amount - ? 
                    WHERE student_id = ?
                """, (amount, amount, sid))
                db.commit()
                flash(f"Payment of ₹{amount} was successful.", "success")
            else:
                flash("Amount exceeds pending fee.", "danger")
        except Exception as e:
            flash(f"Error processing payment: {e}", "danger")
        finally:
            db.close()
    else:
        flash("Invalid payment amount.", "warning")

    return redirect(url_for("student.student_fees"))


# ══════════════════════════════════════════════════════════
#  LIBRARY MODULE
# ══════════════════════════════════════════════════════════
@student_bp.route("/library")
@student_required
def library():
    sid = session["student_id"]
    db = get_db()
    books = db.execute("SELECT * FROM books ORDER BY title").fetchall()
    borrowed = db.execute("""
        SELECT b.*, bk.title, bk.author 
        FROM borrow b
        JOIN books bk ON bk.id = b.book_id
        WHERE b.user_id = ? AND b.role = 'student' AND b.status = 'Borrowed'
    """, (sid,)).fetchall()
    
    borrowed_book_ids = [b["book_id"] for b in borrowed]
    db.close()
    return render_template("student/library.html", books=books, borrowed=borrowed, borrowed_book_ids=borrowed_book_ids)


@student_bp.route("/library/borrow/<int:book_id>", methods=["POST"])
@student_required
def borrow_book(book_id):
    sid = session["student_id"]
    db = get_db()
    
    # check if available
    book = db.execute("SELECT available_copies FROM books WHERE id = ?", (book_id,)).fetchone()
    if book and book["available_copies"] > 0:
        db.execute("UPDATE books SET available_copies = available_copies - 1 WHERE id = ?", (book_id,))
        db.execute("INSERT INTO borrow (user_id, role, book_id) VALUES (?, 'student', ?)", (sid, book_id))
        db.commit()
        flash("Book borrowed successfully.", "success")
    else:
        flash("Book is currently unavailable.", "danger")
        
    db.close()
    return redirect(url_for("student.library"))


@student_bp.route("/library/return/<int:borrow_id>", methods=["POST"])
@student_required
def return_book(borrow_id):
    sid = session["student_id"]
    db = get_db()
    
    borrow_record = db.execute("SELECT * FROM borrow WHERE id = ? AND user_id = ? AND role = 'student' AND status = 'Borrowed'", (borrow_id, sid)).fetchone()
    
    if borrow_record:
        book_id = borrow_record["book_id"]
        db.execute("UPDATE books SET available_copies = available_copies + 1 WHERE id = ?", (book_id,))
        db.execute("UPDATE borrow SET status = 'Returned', return_date = date('now') WHERE id = ?", (borrow_id,))
        db.commit()
        flash("Book returned successfully.", "success")
    else:
        flash("Invalid return request.", "danger")
        
    db.close()
    return redirect(url_for("student.library"))
