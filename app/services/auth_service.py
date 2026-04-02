import bcrypt
from app.repositories import user_repository


def login(db, email, password):
    if not email or not password:
        raise ValueError("Email and password are required.")

    user = user_repository.get_user_by_email(db, email)

    if not user:
        raise PermissionError("Invalid credentials.")

    if user["status"] != "active":
        raise PermissionError("This account is not active.")

    if not bcrypt.checkpw(password.encode("utf-8"), user["password_hash"].encode("utf-8")):
        raise PermissionError("Invalid credentials.")

    return {
        "user_id": user["user_id"],
        "society_id": user["society_id"],
        "role": user["role"],
        "first_name": user["first_name"],
        "last_name": user["last_name"],
    }
