"""
Admin routes — login, dashboard, CRUD students/faculty/courses, registrations.
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models import get_db

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(f):
    """Decorator to enforce admin session."""
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Please log in as admin.", "warning")
            return redirect(url_for("admin.login"))
        return f(*args, **kwargs)
    return decorated


# ── Auth ─────────────────────────────────────────────────
@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        db = get_db()
        admin = db.execute(
            "SELECT * FROM admins WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()
        db.close()
        if admin:
            session["admin_id"] = admin["id"]
            session["admin_user"] = admin["username"]
            session["role"] = "admin"
            flash("Welcome, Admin!", "success")
            return redirect(url_for("admin.dashboard"))
        flash("Invalid credentials.", "danger")
    return render_template("admin/login.html")


@admin_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))


# ── Dashboard ────────────────────────────────────────────
@admin_bp.route("/dashboard")
@admin_required
def dashboard():
    db = get_db()
    stats = {
        "students": db.execute("SELECT COUNT(*) AS c FROM students").fetchone()["c"],
        "faculty":  db.execute("SELECT COUNT(*) AS c FROM faculty").fetchone()["c"],
        "courses":  db.execute("SELECT COUNT(*) AS c FROM courses").fetchone()["c"],
        "regs":     db.execute("SELECT COUNT(*) AS c FROM registrations").fetchone()["c"],
    }
    recent_students = db.execute(
        "SELECT id, name, email, username FROM students ORDER BY id DESC LIMIT 5"
    ).fetchall()
    recent_announcements = db.execute(
        "SELECT * FROM announcements ORDER BY date DESC LIMIT 5"
    ).fetchall()
    db.close()
    return render_template("admin/dashboard.html", stats=stats,
                           recent_students=recent_students,
                           recent_announcements=recent_announcements)


# ══════════════════════════════════════════════════════════
#  STUDENTS CRUD
# ══════════════════════════════════════════════════════════
@admin_bp.route("/students")
@admin_required
def students_list():
    db = get_db()
    students = db.execute("SELECT * FROM students ORDER BY name").fetchall()
    db.close()
    return render_template("admin/students_list.html", students=students)


@admin_bp.route("/students/add", methods=["GET", "POST"])
@admin_required
def students_add():
    if request.method == "POST":
        db = get_db()
        try:
            db.execute(
                "INSERT INTO students (name, email, username, age, mobile, address, password) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (request.form["name"], request.form["email"], request.form["username"],
                 request.form.get("age", type=int), request.form["mobile"],
                 request.form["address"], request.form["password"])
            )
            db.commit()
            flash("Student added successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.students_list"))
    return render_template("admin/students_form.html", student=None)


@admin_bp.route("/students/edit/<int:id>", methods=["GET", "POST"])
@admin_required
def students_edit(id):
    db = get_db()
    if request.method == "POST":
        try:
            db.execute(
                "UPDATE students SET name=?, email=?, username=?, age=?, mobile=?, address=?, password=? WHERE id=?",
                (request.form["name"], request.form["email"], request.form["username"],
                 request.form.get("age", type=int), request.form["mobile"],
                 request.form["address"], request.form["password"], id)
            )
            db.commit()
            flash("Student updated.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.students_list"))
    student = db.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()
    db.close()
    if not student:
        flash("Student not found.", "warning")
        return redirect(url_for("admin.students_list"))
    return render_template("admin/students_form.html", student=student)


@admin_bp.route("/students/delete/<int:id>", methods=["POST"])
@admin_required
def students_delete(id):
    db = get_db()
    db.execute("DELETE FROM students WHERE id = ?", (id,))
    db.commit()
    db.close()
    flash("Student deleted.", "info")
    return redirect(url_for("admin.students_list"))


# ══════════════════════════════════════════════════════════
#  FACULTY CRUD
# ══════════════════════════════════════════════════════════
@admin_bp.route("/faculty")
@admin_required
def faculty_list():
    db = get_db()
    faculty = db.execute("SELECT * FROM faculty ORDER BY name").fetchall()
    db.close()
    return render_template("admin/faculty_list.html", faculty=faculty)


@admin_bp.route("/faculty/add", methods=["GET", "POST"])
@admin_required
def faculty_add():
    if request.method == "POST":
        db = get_db()
        try:
            db.execute(
                "INSERT INTO faculty (name, email, username, age, mobile, address, password) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (request.form["name"], request.form["email"], request.form["username"],
                 request.form.get("age", type=int), request.form["mobile"],
                 request.form["address"], request.form["password"])
            )
            db.commit()
            flash("Faculty added successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.faculty_list"))
    return render_template("admin/faculty_form.html", faculty_member=None)


@admin_bp.route("/faculty/edit/<int:id>", methods=["GET", "POST"])
@admin_required
def faculty_edit(id):
    db = get_db()
    if request.method == "POST":
        try:
            db.execute(
                "UPDATE faculty SET name=?, email=?, username=?, age=?, mobile=?, address=?, password=? WHERE id=?",
                (request.form["name"], request.form["email"], request.form["username"],
                 request.form.get("age", type=int), request.form["mobile"],
                 request.form["address"], request.form["password"], id)
            )
            db.commit()
            flash("Faculty updated.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.faculty_list"))
    fac = db.execute("SELECT * FROM faculty WHERE id = ?", (id,)).fetchone()
    db.close()
    if not fac:
        flash("Faculty not found.", "warning")
        return redirect(url_for("admin.faculty_list"))
    return render_template("admin/faculty_form.html", faculty_member=fac)


@admin_bp.route("/faculty/delete/<int:id>", methods=["POST"])
@admin_required
def faculty_delete(id):
    db = get_db()
    db.execute("DELETE FROM faculty WHERE id = ?", (id,))
    db.commit()
    db.close()
    flash("Faculty deleted.", "info")
    return redirect(url_for("admin.faculty_list"))


# ══════════════════════════════════════════════════════════
#  COURSES CRUD
# ══════════════════════════════════════════════════════════
@admin_bp.route("/courses")
@admin_required
def courses_list():
    db = get_db()
    courses = db.execute("""
        SELECT c.*, f.name AS faculty_name
        FROM courses c
        LEFT JOIN faculty f ON f.id = c.faculty_id
        ORDER BY c.semester, c.name
    """).fetchall()
    db.close()
    return render_template("admin/courses_list.html", courses=courses)


@admin_bp.route("/courses/add", methods=["GET", "POST"])
@admin_required
def courses_add():
    db = get_db()
    if request.method == "POST":
        try:
            faculty_id = request.form.get("faculty_id", type=int)
            db.execute(
                "INSERT INTO courses (name, faculty_id, semester, academic_year) VALUES (?, ?, ?, ?)",
                (request.form["name"], faculty_id if faculty_id else None,
                 request.form.get("semester", type=int), request.form["academic_year"])
            )
            db.commit()
            flash("Course added successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.courses_list"))
    faculty = db.execute("SELECT id, name FROM faculty ORDER BY name").fetchall()
    db.close()
    return render_template("admin/courses_form.html", course=None, faculty=faculty)


@admin_bp.route("/courses/edit/<int:id>", methods=["GET", "POST"])
@admin_required
def courses_edit(id):
    db = get_db()
    if request.method == "POST":
        try:
            faculty_id = request.form.get("faculty_id", type=int)
            db.execute(
                "UPDATE courses SET name=?, faculty_id=?, semester=?, academic_year=? WHERE id=?",
                (request.form["name"], faculty_id if faculty_id else None,
                 request.form.get("semester", type=int), request.form["academic_year"], id)
            )
            db.commit()
            flash("Course updated.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.courses_list"))
    course = db.execute("SELECT * FROM courses WHERE id = ?", (id,)).fetchone()
    faculty = db.execute("SELECT id, name FROM faculty ORDER BY name").fetchall()
    db.close()
    if not course:
        flash("Course not found.", "warning")
        return redirect(url_for("admin.courses_list"))
    return render_template("admin/courses_form.html", course=course, faculty=faculty)


@admin_bp.route("/courses/delete/<int:id>", methods=["POST"])
@admin_required
def courses_delete(id):
    db = get_db()
    db.execute("DELETE FROM courses WHERE id = ?", (id,))
    db.commit()
    db.close()
    flash("Course deleted.", "info")
    return redirect(url_for("admin.courses_list"))


# ══════════════════════════════════════════════════════════
#  REGISTRATIONS
# ══════════════════════════════════════════════════════════
@admin_bp.route("/registrations")
@admin_required
def registrations():
    db = get_db()
    regs = db.execute("""
        SELECT r.id, s.name AS student_name, s.username AS student_username,
               c.name AS course_name, c.semester
        FROM registrations r
        JOIN students s ON s.id = r.student_id
        JOIN courses c ON c.id = r.course_id
        ORDER BY c.name, s.name
    """).fetchall()
    db.close()
    return render_template("admin/registrations.html", registrations=regs)


# ══════════════════════════════════════════════════════════
#  FEES DASHBOARD
# ══════════════════════════════════════════════════════════
@admin_bp.route("/fees")
@admin_required
def fees():
    db = get_db()
    
    total_col = db.execute("SELECT SUM(paid_amount) AS s FROM fees").fetchone()["s"] or 0
    total_pen = db.execute("SELECT SUM(pending_amount) AS s FROM fees").fetchone()["s"] or 0

    fees_data = db.execute("""
        SELECT f.*, s.name, s.username
        FROM fees f
        JOIN students s ON s.id = f.student_id
        ORDER BY s.name
    """).fetchall()

    db.close()
    return render_template("admin/fees.html",
                           total_collected=total_col,
                           total_pending=total_pen,
                           fees=fees_data)


# ══════════════════════════════════════════════════════════
#  LIBRARY MODULE
# ══════════════════════════════════════════════════════════
@admin_bp.route("/library")
@admin_required
def library():
    db = get_db()
    books = db.execute("SELECT * FROM books ORDER BY title").fetchall()
    db.close()
    return render_template("admin/library.html", books=books)


@admin_bp.route("/library/add", methods=["GET", "POST"])
@admin_required
def library_add():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        copies = request.form.get("copies", type=int)

        db = get_db()
        try:
            db.execute("INSERT INTO books (title, author, total_copies, available_copies) VALUES (?, ?, ?, ?)",
                       (title, author, copies, copies))
            db.commit()
            flash("Book added to library successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")
        finally:
            db.close()
        return redirect(url_for("admin.library"))
    return render_template("admin/book_form.html")


@admin_bp.route("/library/delete/<int:id>", methods=["POST"])
@admin_required
def library_delete(id):
    db = get_db()
    db.execute("DELETE FROM books WHERE id = ?", (id,))
    db.commit()
    db.close()
    flash("Book deleted from library.", "info")
    return redirect(url_for("admin.library"))
