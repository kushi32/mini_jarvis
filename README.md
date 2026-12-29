# Mini Jarvis

A small voice-and-gesture desk assistant, built step by step.

## Roadmap
- [x] Phase 1: command brain (text in, intent out) with tests
- [x] Phase 2: actions (study mode, play music) with confirmation gate for destructive ones
- [x] Phase 3: voice input (local Whisper, typing fallback)
- [x] Phase 4: gesture logic (open palm held wakes Jarvis, fist/palm detection, state machine)
- [x] Phase 5: correction log + accuracy report (measured, not claimed)
- [ ] Phase 6: real demo recording (record on PC) + talking points below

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

## How it works
Voice (local Whisper, no wifi) or typing -> intent brain -> actions.
Open palm held wakes Jarvis via camera gestures. Destructive actions
need a typed yes. Unknown commands do nothing instead of guessing.

## Talking points (honest)
- Built in phases, each with tests: brain, actions, voice, gestures,
  measurement. 24 tests cover the pure logic.
- Safety by design: confirmation gate for destructive intents,
  unknown bucket instead of guessing.
- Every command is logged with a correct/incorrect mark. Run
  `report` in the app for the real success rate and worst commands.
  No accuracy is claimed until that log has real use in it.
- Known limits: Whisper base can mishear accents and short commands,
  keyword matching only knows listed phrases, camera gestures need
  good light. The log shows exactly where it fails.
