from database import create_user


def signup_user(username, email, password):
    if not username or not email or not password:
        return False, "All fields are required"

    if len(password) < 8:
        return False, "Password must be at least 8 characters"

    # simple admin rule for now
    role = "admin" if username.lower() == "admin" else "user"

    success, result = create_user(username, email, password, role)

    if not success:
        return False, result

    return True, role
