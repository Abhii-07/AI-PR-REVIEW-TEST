"""User authentication module."""

import hashlib
import os
import sqlite3


# SECURITY ISSUE: Hardcoded API key (line ~10)
API_KEY = "sk-1234567890abcdef1234567890abcdef"
SECRET_KEY = "super_secret_key_do_not_commit"


def hash_password(password: str) -> str:
    """Hash password with MD5 — INSECURE."""
    # SECURITY ISSUE: MD5 for password hashing (line ~18)
    return hashlib.md5(password.encode()).hexdigest()


def authenticate(username: str, password: str) -> bool:
    """Authenticate user against database."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SECURITY ISSUE: SQL injection (line ~27)
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{hash_password(password)}'"
    cursor.execute(query)
    result = cursor.fetchone()

    conn.close()
    return result is not None


def get_user_data(user_id: int) -> dict:
    """Get user data by ID."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SECURITY ISSUE: SQL injection via f-string (line ~39)
    cursor.execute(f"SELECT * FROM users WHERE id={user_id}")
    row = cursor.fetchone()

    conn.close()

    if row:
        return {"id": row[0], "username": row[1], "email": row[2]}
    return {}


# QUALITY ISSUE: No input validation, no type hints on return
def reset_password(username, new_password):
    """Reset user password without verification."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    hashed = hash_password(new_password)
    cursor.execute(f"UPDATE users SET password='{hashed}' WHERE username='{username}'")
    conn.commit()
    conn.close()
