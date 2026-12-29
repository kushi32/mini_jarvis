from measure import load_log, log_command, report


def test_empty_report_is_honest():
    assert report([]) == {"total": 0, "success_rate": None, "worst": []}


def test_success_rate_and_worst():
    entries = [
        {"heard": "study mode", "intent": "study_mode", "correct": True},
        {"heard": "play music", "intent": "play_music", "correct": True},
        {"heard": "study mode", "intent": "unknown", "correct": False},
        {"heard": "study mode", "intent": "unknown", "correct": False},
    ]
    result = report(entries)
    assert result["total"] == 4
    assert result["success_rate"] == 50.0
    assert result["worst"][0] == ("study mode", 2)


def test_log_round_trip(tmp_path):
    path = str(tmp_path / "log.json")
    log_command("study mode", "study_mode", True, path=path)
    log_command("blah", "unknown", False, path=path)
    entries = load_log(path)
    assert len(entries) == 2
    assert entries[0]["intent"] == "study_mode"
