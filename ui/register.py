from utils.helpers import get_db_connection, hash_password


def register_user(username: str, email: str, password: str) -> bool:
    password_hash = hash_password(password)

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash)
        )

        conn.commit()
        conn.close()
        return True

    except Exception as e:
        print("Registration error:", e)
        return False
