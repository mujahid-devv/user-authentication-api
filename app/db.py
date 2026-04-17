
from typing import Optional

_users: dict[str, dict] = {}


def get_user_by_email(email: str) -> Optional[dict]:
    return _users.get(email)


def get_user_by_id(user_id: str) -> Optional[dict]:
    for user in _users.values():
        if user["id"] == user_id:
            return user
    return None


def create_user(user_id: str, email: str, hashed_password: str) -> dict:
    """Insert a new user record."""
    record = {
        "id": user_id,
        "email": email,
        "hashed_password": hashed_password,
    }
    _users[email] = record
    return record
