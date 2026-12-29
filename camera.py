"""Mini Jarvis camera plumbing: webcam frames to hand landmarks.

Reuses the gesture-volume MediaPipe Tasks setup. Optional layer:
if the camera or MediaPipe is unavailable, Jarvis still runs by
voice and typing.
"""

import os
import urllib.request

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/1/hand_landmarker.task"
)
MODEL_PATH = "hand_landmarker.task"


def _ensure_model():
    if not os.path.exists(MODEL_PATH):
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    return MODEL_PATH


def hand_landmarks():
    """Yield (x, y) landmark lists per frame, or None if no hand.

    Raises if camera/MediaPipe is unavailable; caller falls back.
    """
    import cv2
    import mediapipe as mp
    from mediapipe.tasks import python as mp_python
    from mediapipe.tasks.python import vision

    options = vision.HandLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=_ensure_model()),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
    )
    landmarker = vision.HandLandmarker.create_from_options(options)
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("camera unavailable")
    timestamp = 0
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                yield None
                continue
            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            timestamp += 33
            result = landmarker.detect_for_video(image, timestamp)
            if result.hand_landmarks:
                yield [(lm.x, lm.y) for lm in result.hand_landmarks[0]]
            else:
                yield None
    finally:
        camera.release()
