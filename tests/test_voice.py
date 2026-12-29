from voice import listen


def test_voice_text_is_returned():
    result = listen(transcribe=lambda: "study mode",
                    ask=lambda prompt: "typed")
    assert result == "study mode"


def test_mic_failure_falls_back_to_typing():
    def broken():
        raise RuntimeError("no mic")

    result = listen(transcribe=broken, ask=lambda prompt: "play music")
    assert result == "play music"


def test_silence_falls_back_to_typing():
    result = listen(transcribe=lambda: "",
                    ask=lambda prompt: "timer")
    assert result == "timer"
