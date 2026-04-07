"""GET/POST/PUT/DELETE /semesters"""
from flask import Blueprint, jsonify, request

from models.database import get_db

semesters_bp = Blueprint("semesters", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@semesters_bp.route("/semesters", methods=["GET"])
def list_semesters():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, term, year, academic_year FROM semesters ORDER BY year DESC, term DESC")
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@semesters_bp.route("/semesters", methods=["POST"])
def create_semester():
    data = request.get_json(silent=True) or {}
    term = (data.get("term") or "").strip().capitalize()
    year = data.get("year")
    academic_year = (data.get("academic_year") or "").strip()

    if term not in ("Fall", "Winter") or not year or not academic_year:
        return jsonify({"error": "term (Fall/Winter), year, academic_year required"}), 400

    try:
        year = int(year)
    except (TypeError, ValueError):
        return jsonify({"error": "year must be integer"}), 400

    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO semesters (term, year, academic_year) VALUES (?, ?, ?)",
            (term, year, academic_year),
        )
        conn.commit()
        semester_id = cur.lastrowid
        cur.execute("SELECT id, term, year, academic_year FROM semesters WHERE id = ?", (semester_id,))
        result = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not create semester: {str(e)}"}), 400
    conn.close()
    return jsonify(result), 201


@semesters_bp.route("/semesters/<int:semester_id>", methods=["PUT"])
def update_semester(semester_id):
    data = request.get_json(silent=True) or {}
    term = (data.get("term") or "").strip().capitalize()
    year = data.get("year")
    academic_year = (data.get("academic_year") or "").strip()

    if term not in ("Fall", "Winter") or not year or not academic_year:
        return jsonify({"error": "term (Fall/Winter), year, academic_year required"}), 400

    try:
        year = int(year)
    except (TypeError, ValueError):
        return jsonify({"error": "year must be integer"}), 400

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM semesters WHERE id = ?", (semester_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "semester not found"}), 404

    try:
        cur.execute(
            "UPDATE semesters SET term = ?, year = ?, academic_year = ? WHERE id = ?",
            (term, year, academic_year, semester_id),
        )
        conn.commit()
        cur.execute("SELECT id, term, year, academic_year FROM semesters WHERE id = ?", (semester_id,))
        result = dict(cur.fetchone())
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({"error": f"Could not update semester: {str(e)}"}), 400

    conn.close()
    return jsonify(result), 200


@semesters_bp.route("/semesters/<int:semester_id>", methods=["DELETE"])
def delete_semester(semester_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM semesters WHERE id = ?", (semester_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "semester not found"}), 404

    cur.execute("DELETE FROM semesters WHERE id = ?", (semester_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "semester deleted"}), 200
