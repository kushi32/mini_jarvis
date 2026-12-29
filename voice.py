"""Mini Jarvis voice input: mic in, text out.

Whisper runs locally (faster-whisper, tiny.en model) so no wifi is
needed and voice never leaves the PC. If the mic or model fails,
Jarvis falls back to typing - voice is a layer, not the foundation.
"""

SAMPLE_RATE = 16000
SECONDS = 3

_model = None


def _load_model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel

        _model = WhisperModel("tiny.en", device="cpu", compute_type="int8")
    return _model


def record_and_transcribe():
    """Record a few seconds from the mic and return the text."""
    import sounddevice as sd

    print(f"Listening for {SECONDS} seconds... speak now")
    audio = sd.rec(
        int(SECONDS * SAMPLE_RATE), samplerate=SAMPLE_RATE,
        channels=1, dtype="float32",
    )
    sd.wait()
    segments, _info = _load_model().transcribe(
        audio.flatten(),
        language="en",
        vad_filter=True,
        initial_prompt="study mode, play music, pause, stop music, timer, quit",
        beam_size=1,
    )
    return " ".join(segment.text for segment in segments).strip()


def listen(transcribe=record_and_transcribe, ask=input):
    """Return a command string, by voice if possible, else typed."""
    try:
        text = transcribe()
    except Exception:
        text = ""
    if not text:
        return ask("Type command instead: ")
    print(f"Heard: {text}")
    return text
