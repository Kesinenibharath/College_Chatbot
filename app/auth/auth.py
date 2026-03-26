import json
import os

USERS_FILE = os.path.join(os.path.dirname(__file__), "users.json")


def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)


def authenticate(username, password):
    users = load_users()

    if username in users and users[username]["password"] == password:
        return {
            "username": username,
            "role": users[username]["role"]
        }

    return None