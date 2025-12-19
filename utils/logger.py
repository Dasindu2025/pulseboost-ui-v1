import json
import os
from datetime import datetime

LOG_DIR = "data/logs"
LOG_FILE = os.path.join(LOG_DIR, "actions.log")


def log_action(action_data: dict):
    os.makedirs(LOG_DIR, exist_ok=True)

    entry = {
        "timestamp": datetime.now().isoformat(),
        "data": action_data
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
