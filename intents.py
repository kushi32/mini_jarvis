"""Mini Jarvis command brain: text in, intent plus slots out.

Pure logic only. Slots are the details inside a command, like the
song name in "play magale" or the length in "timer 10 seconds".
Anything unrecognised is "unknown" rather than a guess.
"""

import re

INTENTS = {
    "study_mode": ["study mode", "start studying", "focus mode"],
    "play_music": ["play music", "play some music", "play song",
                   "play a song", "music on", "play"],
    "pause": ["pause", "stop music", "stop the music"],
    "timer": ["remind me", "set a timer", "timer"],
}

# Whisper mishearings of known songs, corrected before searching.
# Add entries here when the log shows a repeat mishearing.
SONG_ALIASES = {
    "muggly": "magale",
    "empathy": "magale",
    "magale": "magale",
}

# words that are not part of a song name
_FILLER = {"some", "a", "the", "music", "song", "please", "jarvis"}


def _song_query(text):
    match = re.search(r"\bplay\b(.*)", text)
    if not match:
        return None
    words = [w.strip(".,!?") for w in match.group(1).split()]
    words = [w for w in words if w and w not in _FILLER]
    query = " ".join(words) or None
    if query:
        query = SONG_ALIASES.get(query, query)
    return query


def _duration_seconds(text):
    match = re.search(r"(\d+(?:\.\d+)?)\s*(seconds?|secs?|minutes?|mins?|hours?|hrs?)", text)
    if not match:
        return None
    value = float(match.group(1))
    unit = match.group(2)
    if unit.startswith("hour") or unit.startswith("hr"):
        return value * 3600
    if unit.startswith("min"):
        return value * 60
    return value


def parse(text):
    """Return {'intent':..., 'raw':..., plus any slots found}."""
    text = text.lower().strip()
    for intent, phrases in INTENTS.items():
        for phrase in phrases:
            if phrase in text:
                result = {"intent": intent, "raw": text}
                if intent == "play_music":
                    result["query"] = _song_query(text)
                if intent == "timer":
                    result["duration_seconds"] = _duration_seconds(text)
                return result
    return {"intent": "unknown", "raw": text}
