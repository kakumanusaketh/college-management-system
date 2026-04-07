"""GET/POST /marks"""
from flask import Blueprint, jsonify, request

from models.database import get_db

marks_bp = Blueprint("marks", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@marks_bp.route("/marks", methods=["GET"])
def list_marks():
    student = request.args.get("student")
    conn = get_db()
    cur = conn.cursor()
    if student:
        cur.execute(
            "SELECT * FROM marks WHERE student_username = ? ORDER BY id DESC",
            (student,),
        )
    else:
        cur.execute("SELECT * FROM marks ORDER BY id DESC")
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@marks_bp.route("/marks", methods=["POST"])
def create_mark():
    data = request.get_json(silent=True) or {}
    course = (data.get("course") or "").strip()
    student_username = (data.get("student_username") or "").strip()
    marked_by = (data.get("marked_by") or "").strip()
    score = data.get("score")
    max_score = data.get("max_score", 100)

    try:
        score = float(score)
        max_score = float(max_score)
    except (TypeError, ValueError):
        return jsonify({"error": "score and max_score must be numbers"}), 400

    if not all([course, student_username, marked_by]) or max_score <= 0:
        return (
            jsonify(
                {"error": "course, student_username, marked_by required; max_score > 0"}
            ),
            400,
        )

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO marks (course, student_username, score, max_score, marked_by)
        VALUES (?, ?, ?, ?, ?)
        """,
        (course, student_username, score, max_score, marked_by),
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.execute("SELECT * FROM marks WHERE id = ?", (new_id,))
    row = dict(cur.fetchone())
    conn.close()
    return jsonify(row), 201
