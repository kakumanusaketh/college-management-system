"""
Hardcoded portal users (no password hashing — academic demo only).
"""
USERS = {
    "student": {
        "password": "student123",
        "role": "student",
        "display_name": "Alex Student",
    },
    "faculty": {
        "password": "faculty123",
        "role": "faculty",
        "display_name": "Dr. Faculty",
    },
    "admin": {
        "password": "admin123",
        "role": "admin",
        "display_name": "Admin User",
    },
}


def verify_login(username: str, password: str):
    """Return user public profile dict if credentials match, else None."""
    u = USERS.get(username)
    if not u or u["password"] != password:
        return None
    return {
        "username": username,
        "role": u["role"],
        "display_name": u["display_name"],
    }
