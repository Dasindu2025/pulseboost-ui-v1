from utils.helpers import get_db_connection, verify_password
import config


def login_user(username_or_email: str, password: str):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? OR email = ?",
        (username_or_email, username_or_email)
    )

    user = cursor.fetchone()
    conn.close()

    if user is None:
        return None

    if verify_password(password, user["password_hash"]):
        config.current_user = {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"]
        }
        return config.current_user

    return None
