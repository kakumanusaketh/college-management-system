"""GET/POST /timetable"""
from flask import Blueprint, jsonify, request

from models.database import get_db

timetable_bp = Blueprint("timetable", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@timetable_bp.route("/timetable", methods=["GET"])
def list_timetable():
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM timetable ORDER BY day ASC, time_slot ASC, id ASC",
    )
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@timetable_bp.route("/timetable", methods=["POST"])
def create_timetable_entry():
    data = request.get_json(silent=True) or {}
    day = (data.get("day") or "").strip()
    time_slot = (data.get("time_slot") or "").strip()
    course = (data.get("course") or "").strip()
    room = (data.get("room") or "").strip()
    faculty_username = (data.get("faculty_username") or "").strip()

    if not all([day, time_slot, course, room, faculty_username]):
        return (
            jsonify(
                {
                    "error": "day, time_slot, course, room, faculty_username required",
                }
            ),
            400,
        )

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO timetable (day, time_slot, course, room, faculty_username)
        VALUES (?, ?, ?, ?, ?)
        """,
        (day, time_slot, course, room, faculty_username),
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.execute("SELECT * FROM timetable WHERE id = ?", (new_id,))
    row = dict(cur.fetchone())
    conn.close()
    return jsonify(row), 201
