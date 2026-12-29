from gestures import HoldDetector, JarvisState, is_fist, is_open_palm


def make_hand(curled):
    """Fake 21 landmarks. Wrist at origin, PIPs at distance 0.5."""
    landmarks = [(0.0, 0.0)] * 21
    for tip, pip in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        landmarks[pip] = (0.0, 0.5)
        landmarks[tip] = (0.0, 0.3 if curled else 0.9)
    return landmarks


def test_open_palm_detected():
    assert is_open_palm(make_hand(curled=False))
    assert not is_fist(make_hand(curled=False))


def test_fist_detected():
    assert is_fist(make_hand(curled=True))
    assert not is_open_palm(make_hand(curled=True))


def test_hold_needs_full_duration():
    detector = HoldDetector(frames_needed=3)
    assert detector.update(True) is False
    assert detector.update(True) is False
    assert detector.update(True) is True


def test_hold_resets_when_gesture_breaks():
    detector = HoldDetector(frames_needed=3)
    detector.update(True)
    detector.update(True)
    detector.update(False)
    assert detector.update(True) is False


def test_palm_held_wakes_jarvis():
    jarvis = JarvisState(palm_frames=3)
    palm = make_hand(curled=False)
    assert jarvis.update(palm) == "idle"
    assert jarvis.update(palm) == "idle"
    assert jarvis.update(palm) == "listening"
    jarvis.command_done()
    assert jarvis.state == "idle"


def test_fist_in_idle_does_nothing():
    jarvis = JarvisState(palm_frames=2)
    fist = make_hand(curled=True)
    assert jarvis.update(fist) == "idle"
    assert jarvis.update(fist) == "idle"
