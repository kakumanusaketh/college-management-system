"""GET/POST /attendance"""
from flask import Blueprint, jsonify, request

from models.database import get_db

attendance_bp = Blueprint("attendance", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@attendance_bp.route("/attendance", methods=["GET"])
def list_attendance():
    student = request.args.get("student")
    conn = get_db()
    cur = conn.cursor()
    if student:
        cur.execute(
            "SELECT * FROM attendance WHERE student_username = ? ORDER BY date DESC, id DESC",
            (student,),
        )
    else:
        cur.execute("SELECT * FROM attendance ORDER BY date DESC, id DESC")
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@attendance_bp.route("/attendance", methods=["POST"])
def create_attendance():
    data = request.get_json(silent=True) or {}
    course = (data.get("course") or "").strip()
    student_username = (data.get("student_username") or "").strip()
    status = (data.get("status") or "").strip()
    date = (data.get("date") or "").strip()
    marked_by = (data.get("marked_by") or "").strip()

    if not all([course, student_username, status, date, marked_by]):
        return (
            jsonify(
                {
                    "error": "course, student_username, status, date, marked_by required",
                }
            ),
            400,
        )

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO attendance (course, student_username, status, date, marked_by)
        VALUES (?, ?, ?, ?, ?)
        """,
        (course, student_username, status, date, marked_by),
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.execute("SELECT * FROM attendance WHERE id = ?", (new_id,))
    row = dict(cur.fetchone())
    conn.close()
    return jsonify(row), 201
