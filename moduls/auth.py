from functools import wraps
from flask import (
    session,
    redirect,
    url_for,
    flash
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from modules.database import get_connection


def register_user(username, password):

    if len(username) < 3:
        raise ValueError("Username must have 3 characters")

    if len(password) < 12:
        raise ValueError("Password must have 12 characters")

    password_hash = generate_password_hash(password)

    try:

        with get_connection() as db:

            db.execute("""
                INSERT INTO users (
                    username,
                    password_hash
                )
                VALUES (?, ?)
            """, (username, password_hash))

        return True

    except Exception as error:

        if "UNIQUE constraint failed" in str(error):
            raise ValueError("Username already exists")

        raise


def authenticate_user(username, password):

    with get_connection() as db:

        user = db.execute("""
            SELECT * FROM users
            WHERE username = ?
        """, (username,)).fetchone()

    if user and check_password_hash(
        user["password_hash"],
        password
    ):
        return user["id"]

    return None


def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper

