"""Mini Jarvis actions: intent in, something happens.

Harmless actions run straight away. Destructive intents must pass a
confirmation gate first. Unknown intents do nothing - Jarvis never
guesses when actions are real.
"""

import os
import subprocess
import threading
import time
import webbrowser


def study_mode():
    # study-streak is a separate repo, usually cloned next to this one
    candidates = [
        os.path.join("..", "study-streak", "study_streak.py"),
        "study_streak.py",
    ]
    script = next((c for c in candidates if os.path.exists(c)), None)
    if script is None:
        print("study-streak not found. Clone it next to mini_jarvis:")
        print("git clone https://github.com/kushi32/study-streak.git")
        return
    subprocess.Popen(
        ["python", script, "start", "--subject", "RB2203"]
    )


def play_music():
    # "spotify:" is the desktop app's own protocol, so Windows opens
    # the app instead of the browser. Fall back to the web player
    # on systems without os.startfile or the app installed.
    try:
        os.startfile("spotify:")
    except (AttributeError, OSError):
        webbrowser.open("https://open.spotify.com")


def pause():
    # Windows media play/pause key, works with Spotify app
    try:
        import ctypes
        VK_MEDIA_PLAY_PAUSE = 0xB3
        ctypes.windll.user32.keybd_event(VK_MEDIA_PLAY_PAUSE, 0, 0, 0)
        ctypes.windll.user32.keybd_event(VK_MEDIA_PLAY_PAUSE, 0, 2, 0)
    except Exception:
        print("Pause only works on Windows.")


def timer():
    minutes = input("Timer minutes: ").strip()
    try:
        seconds = float(minutes) * 60
    except ValueError:
        print("Not a number, timer cancelled.")
        return
    def ring():
        time.sleep(seconds)
        print("\nTimer done!")
        try:
            import winsound
            winsound.Beep(880, 600)
        except Exception:
            pass
    threading.Thread(target=ring, daemon=True).start()
    print(f"Timer set for {minutes} minutes.")


ACTIONS = {
    "study_mode": study_mode,
    "play_music": play_music,
    "pause": pause,
    "timer": timer,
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
