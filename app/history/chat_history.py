import os
import json

BASE_DIR = "data/history"


def get_user_dir(username):
    user_dir = os.path.join(BASE_DIR, username)
    os.makedirs(user_dir, exist_ok=True)
    return user_dir


def list_chats(username):
    user_dir = get_user_dir(username)
    return sorted(os.listdir(user_dir))


def load_chat(username, chat_id):
    file_path = os.path.join(get_user_dir(username), chat_id)

    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)

    return []


def save_chat(username, chat_id, messages):
    file_path = os.path.join(get_user_dir(username), chat_id)

    with open(file_path, "w") as f:
        json.dump(messages, f, indent=2)


def create_new_chat(username):
    chats = list_chats(username)
    chat_id = f"chat_{len(chats) + 1}.json"
    return chat_id