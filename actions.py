"""Mini Jarvis actions: intent in, something happens.

Harmless actions run straight away. Destructive intents must pass a
confirmation gate first. Unknown intents do nothing - Jarvis never
guesses when actions are real.
"""

import subprocess
import webbrowser


def study_mode():
    subprocess.Popen(
        ["python", "study_streak.py", "start", "--subject", "RB2203"]
    )


def play_music():
    webbrowser.open("https://open.spotify.com")


ACTIONS = {
    "study_mode": study_mode,
    "play_music": play_music,
}

NEEDS_CONFIRM = {"shutdown", "delete_files"}


def run(intent, actions=None, confirm=input):
    """Run the action for an intent, asking first if it is destructive."""
    actions = ACTIONS if actions is None else actions
    if intent in NEEDS_CONFIRM:
        answer = confirm(f"Jarvis wants to {intent}. Type yes: ")
        if answer.lower() != "yes":
            return "cancelled"
    action = actions.get(intent)
    if action is None:
        return "unknown, doing nothing"
    action()
    return f"done: {intent}"
