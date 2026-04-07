"""GET/POST/PUT/DELETE /students"""
from flask import Blueprint, jsonify, request

from models.database import get_db

students_bp = Blueprint("students", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@students_bp.route("/students", methods=["GET"])
def list_students():
    username = (request.args.get("username") or "").strip()
    conn = get_db()
    cur = conn.cursor()
    if username:
        cur.execute(
            "SELECT id, name, email, username, age, mobile, address FROM students WHERE username = ? ORDER BY id DESC",
            (username,),
        )
    else:
        cur.execute(
            "SELECT id, name, email, username, age, mobile, address FROM students ORDER BY id DESC"
        )
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@students_bp.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    username = (data.get("username") or "").strip()
    age = data.get("age")
    mobile = (data.get("mobile") or "").strip()
    address = (data.get("address") or "").strip()
    password = (data.get("password") or "").strip()

    if not all([name, email, username, password]):
        return jsonify({"error": "name, email, username, password required"}), 400

    try:
        age = int(age) if age not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify({"error": "age must be an integer"}), 400

    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO students (name, email, username, age, mobile, address, password) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (name, email, username, age, mobile, address, password),
        )
        conn.commit()
        student_id = cur.lastrowid
        cur.execute(
            "SELECT id, name, email, username, age, mobile, address FROM students WHERE id = ?",
            (student_id,),
        )
        result = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not create student: {str(e)}"}), 400
    conn.close()
    return jsonify(result), 201


@students_bp.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    username = (data.get("username") or "").strip()
    age = data.get("age")
    mobile = (data.get("mobile") or "").strip()
    address = (data.get("address") or "").strip()
    password = (data.get("password") or "").strip()

    if not all([name, email, username]):
        return jsonify({"error": "name, email, username required"}), 400

    try:
        age = int(age) if age not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify({"error": "age must be an integer"}), 400

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM students WHERE id = ?", (student_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "student not found"}), 404

    try:
        cur.execute(
            "UPDATE students SET name = ?, email = ?, username = ?, age = ?, mobile = ?, address = ?, password = ? WHERE id = ?",
            (name, email, username, age, mobile, address, password, student_id),
        )
        conn.commit()
        cur.execute(
            "SELECT id, name, email, username, age, mobile, address FROM students WHERE id = ?",
            (student_id,),
        )
        result = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not update student: {str(e)}"}), 400

    conn.close()
    return jsonify(result), 200


@students_bp.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM students WHERE id = ?", (student_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "student not found"}), 404

    cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "student deleted"}), 200
