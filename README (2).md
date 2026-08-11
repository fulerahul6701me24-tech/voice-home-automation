# Voice-Controlled Home Automation Bot

A simulated smart home controlled by voice commands, built with
**Python** and the **SpeechRecognition** library.

## How it works
1. Your voice is captured through the microphone and sent to the Google
   Web Speech API (via the `SpeechRecognition` library) to convert it to text.
2. A **command parser** scans the text for:
   - a **device** (e.g. "fan", "living room light", "AC")
   - an **action** (e.g. "on"/"off", "start"/"stop")
3. The matched device's state is updated in an in-memory dictionary
   representing the "smart home."
4. After every command, a small text dashboard prints the current status
   of all devices.

## Setup
```bash
pip install SpeechRecognition pyaudio
python voice_home_automation.py
```

No working microphone or pyaudio install issues? Run in text mode instead
(type commands rather than speaking):
```bash
python voice_home_automation.py --text
```

## Example commands
- "turn on the fan"
- "switch off bedroom light"
- "turn on ac"
- "exit" (to quit)

## Concepts demonstrated
- Speech-to-text integration
- Rule-based natural language command parsing
- Stateful device simulation
- Graceful fallback (voice -> text mode) for reliability

## Possible extensions
- Add a Tkinter or web-based visual dashboard instead of console text.
- Support more devices and multi-device commands ("turn off all lights").
- Log every command with a timestamp to a CSV file for a usage history feature.

## Project context
Built as part of the CodeTech Technologies Robotics & Automation
internship project list (Project 3: Voice-Controlled Home Automation Bot).
