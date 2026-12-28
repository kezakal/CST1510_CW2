
import sqlite3
import bcrypt


def generate_hash(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def is_valid_hash(password, hashed):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


def add_user(conn, username, password_hash, role="user"):
    cur = conn.cursor()

    cur.execute(
        """INSERT INTO users
        (username, password_hash, role)
        VALUES (?, ?, ?)""",
        (username, password_hash, role)
    )

    conn.commit()


def get_user(conn, username):
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    return cur.fetchone()


def register_user(conn, username, password):
    username = username.strip()

    if not username:
        return False, "Username cannot be empty."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    try:
        password_hash = generate_hash(password)
        add_user(conn, username, password_hash)

    except sqlite3.IntegrityError:
        return False, "Username already exists."

    return True, "Registration successful."


def login_user(conn, username, password):
    user = get_user(conn, username.strip())

    if user and is_valid_hash(password, user[2]):
        return True, "Login successful."

    return False, "Incorrect username or password."


def get_all_users(conn):
    cur = conn.cursor()
    cur.execute("SELECT id, username, role FROM users")
    return cur.fetchall()


def update_role(conn, username, new_role):
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (new_role, username)
    )

    conn.commit()


def delete_user(conn, username):
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    conn.commit()
