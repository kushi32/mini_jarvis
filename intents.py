"""Mini Jarvis command brain: text in, intent out.

Pure logic only - no mic, camera or actions here, so it is easy to test.
Jarvis only knows the phrases listed below. Anything else is "unknown"
rather than a guess; the unknown log later shows what to teach it next.
"""

INTENTS = {
    "study_mode": ["study mode", "start studying", "focus mode"],
    "play_music": ["play music", "play some music", "play song", "play a song", "music on"],
    "pause": ["pause", "stop music", "stop the music"],
    "timer": ["remind me", "set a timer", "timer"],
}


def parse(text):
    """Return {'intent': ..., 'raw': ...} for a command string."""
    text = text.lower().strip()
    for intent, phrases in INTENTS.items():
        for phrase in phrases:
            if phrase in text:
                return {"intent": intent, "raw": text}
    return {"intent": "unknown", "raw": text}
