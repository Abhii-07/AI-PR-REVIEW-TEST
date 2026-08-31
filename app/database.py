"""Database query module."""

import sqlite3
from typing import Any


def search_users(search_term: str) -> list[dict[str, Any]]:
    """Search users by name or email."""
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    # SECURITY ISSUE: SQL injection in LIKE clause (line ~11)
    query = f"SELECT id, name, email FROM users WHERE name LIKE '%{search_term}%' OR email LIKE '%{search_term}%'"
    cursor.execute(query)

    results = []
    for row in cursor.fetchall():
        results.append({"id": row[0], "name": row[1], "email": row[2]})

    conn.close()
    return results


def delete_user(user_id: int, admin_password: str) -> bool:
    """Delete a user — requires admin password."""
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    # SECURITY ISSUE: Hardcoded admin password + SQL injection (line ~27)
    if admin_password == "admin123":
        cursor.execute(f"DELETE FROM users WHERE id={user_id}")
        conn.commit()
        conn.close()
        return True

    conn.close()
    return False


def get_user_orders(user_id: int) -> list[dict]:
    """Get all orders for a user."""
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()

    # Parameterized — this one is OK (for contrast)
    cursor.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,))
    orders = [dict(zip(["id", "user_id", "amount", "status"], row)) for row in cursor.fetchall()]

    conn.close()
    return orders
