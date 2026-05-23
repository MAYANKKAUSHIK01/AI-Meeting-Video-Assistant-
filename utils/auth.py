import json
import hashlib
import os

USERS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "users.json")

def _load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return {}

def _save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    users = _load_users()
    if username in users:
        return False, "Username already exists."
    if not username or not password:
        return False, "Username and password cannot be empty."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."
    
    users[username] = _hash_password(password)
    _save_users(users)
    return True, "Registration successful! Please login."

def verify_login(username, password):
    users = _load_users()
    if username not in users:
        return False
    return users[username] == _hash_password(password)
