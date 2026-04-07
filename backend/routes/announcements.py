"""GET/POST /announcements"""
from datetime import datetime

from flask import Blueprint, jsonify, request

from models.database import get_db

announcements_bp = Blueprint("announcements", __name__)


def _rows(cur):
    return [dict(r) for r in cur.fetchall()]


@announcements_bp.route("/announcements", methods=["GET"])
def list_announcements():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, title, message, target, created_at FROM announcements ORDER BY created_at DESC, id DESC")
    rows = _rows(cur)
    conn.close()
    return jsonify(rows), 200


@announcements_bp.route("/announcements", methods=["POST"])
def create_announcement():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    message = (data.get("message") or "").strip()
    target = (data.get("target") or "").strip().lower()

    if not title or not message or target not in ["students", "faculty", "both"]:
        return jsonify({"error": "title, message and valid target (students|faculty|both) required"}), 400

    created_at = datetime.utcnow().isoformat() + "Z"

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO announcements (title, message, target, created_at) VALUES (?, ?, ?, ?)",
        (title, message, target, created_at),
    )
    conn.commit()
    announcement_id = cur.lastrowid
    cur.execute("SELECT id, title, message, target, created_at FROM announcements WHERE id = ?", (announcement_id,))
    result = dict(cur.fetchone())
    conn.close()
    return jsonify(result), 201
