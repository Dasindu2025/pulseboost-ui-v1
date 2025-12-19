import json
import os

LEARNING_FILE = "data/learning.json"


def save_feedback(profile: str, action: str, success: bool):
    data = []

    if os.path.exists(LEARNING_FILE):
        with open(LEARNING_FILE, "r") as f:
            data = json.load(f)

    data.append({
        "profile": profile,
        "action": action,
        "success": success
    })

    with open(LEARNING_FILE, "w") as f:
        json.dump(data, f, indent=4)
