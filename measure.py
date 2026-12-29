"""Mini Jarvis measurement: log every command, report honestly.

Each entry records what was heard, what Jarvis thought it meant,
and whether that was correct. Accuracy is measured from real use,
never claimed without data.
"""

import json
import os
from collections import Counter

LOG_PATH = "log.json"


def log_command(heard, intent, correct, path=LOG_PATH):
    entries = load_log(path)
    entries.append({"heard": heard, "intent": intent, "correct": correct})
    with open(path, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)
    return entries


def load_log(path=LOG_PATH):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def report(entries):
    """Summarise success rate and most misunderstood commands."""
    total = len(entries)
    if total == 0:
        return {"total": 0, "success_rate": None, "worst": []}
    correct = sum(1 for e in entries if e["correct"])
    wrong = Counter(e["heard"] for e in entries if not e["correct"])
    return {
        "total": total,
        "success_rate": round(correct / total * 100, 1),
        "worst": wrong.most_common(3),
    }
