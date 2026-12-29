# Mini Jarvis

A small voice-and-gesture desk assistant, built step by step.

## Roadmap
- [x] Phase 1: command brain (text in, intent out) with tests
- [x] Phase 2: actions (study mode, play music) with confirmation gate for destructive ones
- [x] Phase 3: voice input (local Whisper, typing fallback)
- [ ] Phase 4: gestures (reuse gesture-volume: pinch = volume, fist = mute)
- [ ] Phase 5: correction log + accuracy report (measured, not claimed)
- [ ] Phase 6: real demo recording + talking points

## Run
```bash
pip install -r requirements.txt   # optional, for voice
python main.py
```
Say a command like "study mode" or "play music". If the mic or
model fails, Jarvis asks you to type instead. Type quit to exit.

## Run tests
```bash
python -m pytest -q
```
