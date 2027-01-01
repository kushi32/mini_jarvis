<div align="center">

![banner](assets/banner.svg)

# Mini Jarvis

A small voice-and-gesture desk assistant, built step by step.

</div>

<details>
<summary><b>roadmap</b></summary>

- [x] phase 1: command brain (text in, intent out) with tests
- [x] phase 2: actions (study mode, play music) with confirmation gate for destructive ones
- [x] phase 3: voice input (local whisper, typing fallback)
- [x] phase 4: gesture logic (open palm held wakes jarvis, fist/palm detection, state machine)
- [x] phase 5: correction log + accuracy report (measured, not claimed)
- [ ] phase 6: real demo recording (record on pc) + talking points below

</details>

<details>
<summary><b>run</b></summary>

```bash
pip install -r requirements.txt   # optional, for voice
python main.py
```
say a command like "study mode" or "play music". if the mic or
model fails, jarvis asks you to type instead. type quit to exit.

</details>

<details>
<summary><b>run tests</b></summary>

```bash
python -m pytest -q
```

</details>

<details>
<summary><b>how it works</b></summary>

voice (local whisper, no wifi) or typing -> intent brain -> actions.
open palm held wakes jarvis via camera gestures. destructive actions
need a typed yes. unknown commands do nothing instead of guessing.

</details>

<details>
<summary><b>talking points (honest)</b></summary>

- built in phases, each with tests: brain, actions, voice, gestures,
  measurement. 24 tests cover the pure logic.
- safety by design: confirmation gate for destructive intents,
  unknown bucket instead of guessing.
- every command is logged with a correct/incorrect mark. run
  `report` in the app for the real success rate and worst commands.
  no accuracy is claimed until that log has real use in it.
- known limits: whisper base can mishear accents and short commands,
  keyword matching only knows listed phrases, camera gestures need
  good light. the log shows exactly where it fails.

</details>

## controls

- hold an open palm up to the camera to wake jarvis
- say or type a command, for example `study mode` or `play music`
- type `report` to see the real success rate from the command log
- destructive actions ask for a typed `yes` before they run
- type `quit` to exit
