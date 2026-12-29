"""Mini Jarvis actions: intent in, something happens.

Harmless actions run straight away. Destructive intents must pass a
confirmation gate first. Unknown intents do nothing - Jarvis never
guesses when actions are real.
"""

import os
import subprocess
import threading
import time
import base64
import json
import urllib.parse
import urllib.request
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


def _media_key():
    import ctypes
    VK_MEDIA_PLAY_PAUSE = 0xB3
    ctypes.windll.user32.keybd_event(VK_MEDIA_PLAY_PAUSE, 0, 0, 0)
    ctypes.windll.user32.keybd_event(VK_MEDIA_PLAY_PAUSE, 0, 2, 0)


# Known songs open by direct track URI, which starts that exact
# track. Search pages only show results and play whatever was on.
KNOWN_TRACKS = {
    "magale": "spotify:track:0sMveuaRdkEHZpCHpCAhvt#0:0.01",
}


def search_spotify(query):
    """Find a track URI for any song name via Spotify search API.

    Needs free Spotify developer credentials in environment variables
    SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET. Returns None if
    credentials are missing or nothing is found.
    """
    client_id = os.environ.get("SPOTIFY_CLIENT_ID")
    secret = os.environ.get("SPOTIFY_CLIENT_SECRET")
    if not client_id or not secret:
        return None
    try:
        auth = base64.b64encode(f"{client_id}:{secret}".encode()).decode()
        token_req = urllib.request.Request(
            "https://accounts.spotify.com/api/token",
            data=b"grant_type=client_credentials",
            headers={"Authorization": f"Basic {auth}"},
        )
        token = json.load(urllib.request.urlopen(token_req, timeout=10))
        search_req = urllib.request.Request(
            "https://api.spotify.com/v1/search?type=track&limit=1&q="
            + urllib.parse.quote(query),
            headers={"Authorization": f"Bearer {token['access_token']}"},
        )
        results = json.load(urllib.request.urlopen(search_req, timeout=10))
        items = results["tracks"]["items"]
        if items:
            return items[0]["uri"] + "#0:0.01"
    except Exception as error:
        print(f'Spotify search failed: {error}')
        return None
    return None


def play_music(query=None):
    """Open Spotify, play the named song if known, else search."""
    if query and query in KNOWN_TRACKS:
        target = KNOWN_TRACKS[query]
        print(f"Playing: {query}")
    elif query and search_spotify(query):
        target = search_spotify(query)
        print(f"Playing: {query}")
    elif query:
        target = "spotify:search:" + urllib.parse.quote(query)
        print(f"Playing: {query}")
    else:
        target = "spotify:"
    try:
        os.startfile(target)
    except (AttributeError, OSError):
        webbrowser.open("https://open.spotify.com/search/" +
                        urllib.parse.quote(query or ""))
        return

    if query and "search:" in target:
        # No API result: Spotify shows search results with a big green
        # play button on the top result. Click it after it loads.
        def click_top_result():
            time.sleep(3)
            try:
                import ctypes
                user32 = ctypes.windll.user32
                width = user32.GetSystemMetrics(0)
                height = user32.GetSystemMetrics(1)
                x = int(width * 0.53)
                y = int(height * 0.27)
                user32.SetCursorPos(x, y)
                user32.mouse_event(0x0002, 0, 0, 0, 0)  # left down
                user32.mouse_event(0x0004, 0, 0, 0, 0)  # left up
            except Exception:
                pass
        threading.Thread(target=click_top_result, daemon=True).start()


def pause():
    # Windows media play/pause key, works with Spotify app
    try:
        _media_key()
    except Exception:
        print("Pause only works on Windows.")


def timer(duration_seconds=None):
    if duration_seconds is None:
        minutes = input("Timer minutes: ").strip()
        try:
            duration_seconds = float(minutes) * 60
        except ValueError:
            print("Not a number, timer cancelled.")
            return
    def ring():
        time.sleep(duration_seconds)
        print("\nTimer done!")
        try:
            import winsound
            winsound.Beep(880, 600)
        except Exception:
            pass
    threading.Thread(target=ring, daemon=True).start()
    print(f"Timer set for {duration_seconds:g} seconds.")


ACTIONS = {
    "study_mode": study_mode,
    "play_music": play_music,
    "pause": pause,
    "timer": timer,
}

NEEDS_CONFIRM = {"shutdown", "delete_files"}


def run(intent, actions=None, confirm=input, slots=None):
    """Run the action for an intent, asking first if it is destructive."""
    actions = ACTIONS if actions is None else actions
    if intent in NEEDS_CONFIRM:
        answer = confirm(f"Jarvis wants to {intent}. Type yes: ")
        if answer.lower() != "yes":
            return "cancelled"
    action = actions.get(intent)
    if action is None:
        return "unknown, doing nothing"
    action(**(slots or {}))
    return f"done: {intent}"
