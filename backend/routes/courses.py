"""GET/POST/PUT/DELETE /courses"""
from flask import Blueprint, jsonify, request

from models.database import get_db

courses_bp = Blueprint("courses", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@courses_bp.route("/courses", methods=["GET"])
def list_courses():
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT courses.id, courses.course_id, courses.name, courses.faculty_id, faculty.name AS faculty_name "
        "FROM courses LEFT JOIN faculty on courses.faculty_id = faculty.id ORDER BY courses.id DESC"
    )
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@courses_bp.route("/courses", methods=["POST"])
def create_course():
    data = request.get_json(silent=True) or {}
    course_id = (data.get("course_id") or "").strip()
    name = (data.get("name") or "").strip()
    faculty_id = data.get("faculty_id")

    if not course_id or not name:
        return jsonify({"error": "course_id and name required"}), 400

    try:
        faculty_id = int(faculty_id) if faculty_id not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify({"error": "faculty_id must be an integer"}), 400

    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO courses (course_id, name, faculty_id) VALUES (?, ?, ?)",
            (course_id, name, faculty_id),
        )
        conn.commit()
        c_id = cur.lastrowid
        cur.execute(
            "SELECT id, course_id, name, faculty_id FROM courses WHERE id = ?", (c_id,)
        )
        result = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not create course: {str(e)}"}), 400

    conn.close()
    return jsonify(result), 201


@courses_bp.route("/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json(silent=True) or {}
    course_code = (data.get("course_id") or "").strip()
    name = (data.get("name") or "").strip()
    faculty_id = data.get("faculty_id")

    if not course_code or not name:
        return jsonify({"error": "course_id and name required"}), 400

    try:
        faculty_id = int(faculty_id) if faculty_id not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify({"error": "faculty_id must be an integer"}), 400

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM courses WHERE id = ?", (course_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "course not found"}), 404

    try:
        cur.execute(
            "UPDATE courses SET course_id = ?, name = ?, faculty_id = ? WHERE id = ?",
            (course_code, name, faculty_id, course_id),
        )
        conn.commit()
        cur.execute("SELECT id, course_id, name, faculty_id FROM courses WHERE id = ?", (course_id,))
        result = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not update course: {str(e)}"}), 400

    conn.close()
    return jsonify(result), 200


@courses_bp.route("/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM courses WHERE id = ?", (course_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "course not found"}), 404

    cur.execute("DELETE FROM courses WHERE id = ?", (course_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "course deleted"}), 200
