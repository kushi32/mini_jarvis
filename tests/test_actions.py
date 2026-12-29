from actions import run


def fake_actions(calls):
    return {
        "study_mode": lambda **kw: calls.append("study_mode"),
        "shutdown": lambda **kw: calls.append("shutdown"),
    }


def test_harmless_action_runs_without_asking():
    calls = []
    result = run("study_mode", actions=fake_actions(calls),
                 confirm=lambda prompt: "no")
    assert result == "done: study_mode"
    assert calls == ["study_mode"]


def test_destructive_action_cancelled_without_yes():
    calls = []
    result = run("shutdown", actions=fake_actions(calls),
                 confirm=lambda prompt: "no")
    assert result == "cancelled"
    assert calls == []


def test_destructive_action_runs_after_yes():
    calls = []
    result = run("shutdown", actions=fake_actions(calls),
                 confirm=lambda prompt: "yes")
    assert result == "done: shutdown"
    assert calls == ["shutdown"]


def test_unknown_intent_does_nothing():
    calls = []
    result = run("unknown", actions=fake_actions(calls),
                 confirm=lambda prompt: "yes")
    assert result == "unknown, doing nothing"
    assert calls == []
