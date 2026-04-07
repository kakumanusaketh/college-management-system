"""
College Management System — Flask app with server-rendered templates.
Run:  python app.py
"""
import os
from flask import Flask, render_template
from models import get_db, init_db
from routes.admin_routes import admin_bp
from routes.student_routes import student_bp
from routes.faculty_routes import faculty_bp

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")


def create_app():
    app = Flask(__name__)
    app.secret_key = "cms-secret-key-2026"
    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB

    # Ensure uploads directory exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Initialise database tables
    with app.app_context():
        init_db()

    # Register blueprints
    app.register_blueprint(admin_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(faculty_bp)

    # ── Homepage ─────────────────────────────────────────
    @app.route("/")
    def home():
        db = get_db()
        announcements = db.execute(
            "SELECT * FROM announcements ORDER BY date DESC LIMIT 5"
        ).fetchall()
        total_students = db.execute("SELECT COUNT(*) AS c FROM students").fetchone()["c"]
        total_faculty  = db.execute("SELECT COUNT(*) AS c FROM faculty").fetchone()["c"]
        total_courses  = db.execute("SELECT COUNT(*) AS c FROM courses").fetchone()["c"]
        db.close()
        return render_template("index.html",
                               announcements=announcements,
                               total_students=total_students,
                               total_faculty=total_faculty,
                               total_courses=total_courses)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
