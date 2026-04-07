"""GET/POST/DELETE /registrations"""
from flask import Blueprint, jsonify, request

from models.database import get_db

registrations_bp = Blueprint("registrations", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@registrations_bp.route("/registrations", methods=["GET"])
def list_registrations():
    student_username = (request.args.get("student_username") or "").strip()
    semester_id = request.args.get("semester_id")

    conn = get_db()
    cur = conn.cursor()

    if student_username:
        cur.execute("SELECT id FROM students WHERE username = ?", (student_username,))
        student = cur.fetchone()
        if not student:
            conn.close()
            return jsonify([]), 200
        student_id = student["id"]
        query = (
            "SELECT sr.id, s.username AS student_username, c.course_id, c.name AS course_name, sem.term, sem.year, sem.academic_year, sr.registered_at "
            "FROM student_registrations sr "
            "JOIN students s ON sr.student_id = s.id "
            "JOIN courses c ON sr.course_id = c.id "
            "JOIN semesters sem ON sr.semester_id = sem.id "
            "WHERE sr.student_id = ? "
        )
        params = [student_id]
        if semester_id:
            query += "AND sr.semester_id = ? "
            params.append(semester_id)
        query += "ORDER BY sem.year DESC, sem.term DESC, c.course_id"
        cur.execute(query, tuple(params))
    else:
        cur.execute(
            "SELECT sr.id, s.username AS student_username, c.course_id, c.name AS course_name, sem.term, sem.year, sem.academic_year, sr.registered_at "
            "FROM student_registrations sr "
            "JOIN students s ON sr.student_id = s.id "
            "JOIN courses c ON sr.course_id = c.id "
            "JOIN semesters sem ON sr.semester_id = sem.id "
            "ORDER BY sem.year DESC, sem.term DESC, s.username, c.course_id"
        )

    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@registrations_bp.route("/registrations", methods=["POST"])
def create_registration():
    data = request.get_json(silent=True) or {}
    student_username = (data.get("student_username") or "").strip()
    course_id = (data.get("course_id") or "").strip()
    semester_id = data.get("semester_id")

    if not all([student_username, course_id, semester_id]):
        return jsonify({"error": "student_username, course_id, semester_id required"}), 400

    try:
        semester_id = int(semester_id)
    except (TypeError, ValueError):
        return jsonify({"error": "semester_id must be integer"}), 400

    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT id FROM students WHERE username = ?", (student_username,))
    student = cur.fetchone()
    if not student:
        conn.close()
        return jsonify({"error": "student not found"}), 404

    cur.execute("SELECT id FROM courses WHERE course_id = ?", (course_id,))
    course = cur.fetchone()
    if not course:
        conn.close()
        return jsonify({"error": "course not found"}), 404

    cur.execute("SELECT id FROM semesters WHERE id = ?", (semester_id,))
    semester = cur.fetchone()
    if not semester:
        conn.close()
        return jsonify({"error": "semester not found"}), 404

    try:
        cur.execute(
            "INSERT INTO student_registrations (student_id, course_id, semester_id, registered_at) VALUES (?, ?, ?, datetime('now'))",
            (student["id"], course["id"], semester_id),
        )
        conn.commit()
        registration_id = cur.lastrowid
        cur.execute("SELECT id FROM student_registrations WHERE id = ?", (registration_id,))
        created = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not register course: {str(e)}"}), 400

    conn.close()
    return jsonify({"id": created["id"], "message": "registered"}), 201


@registrations_bp.route("/registrations/<int:registration_id>", methods=["DELETE"])
def delete_registration(registration_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM student_registrations WHERE id = ?", (registration_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "registration not found"}), 404

    cur.execute("DELETE FROM student_registrations WHERE id = ?", (registration_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "registration deleted"}), 200
