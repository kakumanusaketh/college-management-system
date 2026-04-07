"""POST /login — validate users from DB and admin fallback."""
from flask import Blueprint, jsonify, request

from models.database import get_db
from models.users import verify_login as fallback_login

auth_bp = Blueprint("auth", __name__)


def _find_db_user(username, password):
    conn = get_db()
    cur = conn.cursor()
    user = None

    cur.execute(
        "SELECT id, name, role FROM (SELECT id, name, 'student' AS role, username, password FROM students UNION ALL SELECT id, name, 'faculty' AS role, username, password FROM faculty) WHERE username = ? AND password = ?",
        (username, password),
    )
    row = cur.fetchone()
    if row:
        user = {"username": username, "role": row["role"], "display_name": row["name"]}
    conn.close()
    return user


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""

    if not username or not password:
        return jsonify({"error": "username and password required"}), 400

    user = _find_db_user(username, password)
    if not user:
        user = fallback_login(username, password)

    if not user:
        return jsonify({"error": "invalid credentials"}), 401

    return jsonify({"user": user}), 200
