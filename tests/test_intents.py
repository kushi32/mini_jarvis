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


def test_play_named_song_extracts_query():
    result = parse("play magale")
    assert result["intent"] == "play_music"
    assert result["query"] == "magale"


def test_play_music_has_no_query():
    assert parse("play some music")["query"] is None


def test_timer_seconds_slot():
    result = parse("timer 10 seconds")
    assert result["intent"] == "timer"
    assert result["duration_seconds"] == 10


def test_timer_minutes_slot():
    assert parse("set a timer for 5 minutes")["duration_seconds"] == 300
