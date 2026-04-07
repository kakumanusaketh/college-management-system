"""GET/POST /assignments"""
from flask import Blueprint, jsonify, request

from models.database import get_db

assignments_bp = Blueprint("assignments", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@assignments_bp.route("/assignments", methods=["GET"])
def list_assignments():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM assignments ORDER BY due_date ASC, id DESC")
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@assignments_bp.route("/assignments", methods=["POST"])
def create_assignment():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    course = (data.get("course") or "").strip()
    due_date = (data.get("due_date") or "").strip()
    description = (data.get("description") or "").strip()
    created_by = (data.get("created_by") or "").strip()

    if not all([title, course, due_date, created_by]):
        return (
            jsonify(
                {"error": "title, course, due_date, created_by required"},
            ),
            400,
        )

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO assignments (title, course, due_date, description, created_by)
        VALUES (?, ?, ?, ?, ?)
        """,
        (title, course, due_date, description or "", created_by),
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.execute("SELECT * FROM assignments WHERE id = ?", (new_id,))
    row = dict(cur.fetchone())
    conn.close()
    return jsonify(row), 201
