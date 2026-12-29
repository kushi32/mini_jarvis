from intents import parse


def test_study_mode_exact():
    assert parse("study mode")["intent"] == "study_mode"


def test_case_insensitive():
    assert parse("Jarvis, FOCUS MODE please")["intent"] == "study_mode"


def test_phrase_inside_sentence():
    assert parse("jarvis please start studying now")["intent"] == "study_mode"


def test_play_music():
    assert parse("play music")["intent"] == "play_music"


def test_stop_music_is_pause_not_play():
    assert parse("stop music")["intent"] == "pause"


def test_timer():
    assert parse("remind me in 25 minutes")["intent"] == "timer"


def test_unknown_does_not_guess():
    assert parse("concentration mode")["intent"] == "unknown"


def test_raw_is_kept():
    assert parse("  Play Song  ")["raw"] == "play song"
