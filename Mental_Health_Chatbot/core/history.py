import json
from pathlib import Path

# Built relative to this file (not the current working directory), so this
# works no matter where the app/script is launched from.
HISTORY_FILE = Path(__file__).resolve().parent.parent / "data" / "history.json"


def load_history():
    """
    Load chat history from history.json.
    Returns an empty list if the file doesn't exist or is invalid.
    """

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

            if isinstance(history, list):
                return history

            return []
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_history(messages):
    """
    Save chat history to history.json.
    """

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4, ensure_ascii=False)


def clear_history():
    """
    Clear all chat history.
    """

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)


def add_message(role, content, timestamp):
    """
    Add a single message to the history file.
    """

    history = load_history()

    history.append({
        "role": role,
        "content": content,
        "timestamp": timestamp
    })

    save_history(history)
