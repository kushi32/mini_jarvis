"""Mini Jarvis gestures: hand landmarks in, gesture state out.

Pure logic only, reusing the gesture-volume approach: a finger is
curled when its tip is closer to the wrist than its PIP joint, and
straight when farther. Fist is all four curled, open palm is all
four straight. Camera and MediaPipe plumbing lives elsewhere.
"""

import math

# (tip, pip) landmark indexes per finger, thumb ignored
FINGERS = [(8, 6), (12, 10), (16, 14), (20, 18)]


def _distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _curled(landmarks):
    wrist = landmarks[0]
    return [
        _distance(landmarks[tip], wrist) < _distance(landmarks[pip], wrist)
        for tip, pip in FINGERS
    ]


def is_fist(landmarks):
    return all(_curled(landmarks))


def is_open_palm(landmarks):
    return not any(_curled(landmarks))


class HoldDetector:
    """True only after a gesture is held for N frames in a row.

    Stops a hand passing the camera from triggering Jarvis.
    """

    def __init__(self, frames_needed=30):
        self.frames_needed = frames_needed
        self.count = 0

    def update(self, gesture_seen):
        self.count = self.count + 1 if gesture_seen else 0
        return self.count >= self.frames_needed


class JarvisState:
    """Idle ignores gestures. Open palm held wakes Jarvis to listen."""

    def __init__(self, palm_frames=30):
        self.state = "idle"
        self.palm = HoldDetector(palm_frames)

    def update(self, landmarks):
        """Feed one frame of landmarks, return the current state."""
        if self.state == "idle" and landmarks is not None:
            if self.palm.update(is_open_palm(landmarks)):
                self.state = "listening"
                self.palm.count = 0
        return self.state

    def command_done(self):
        self.state = "idle"
