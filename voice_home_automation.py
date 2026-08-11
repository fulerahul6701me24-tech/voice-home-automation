"""
Voice-Controlled Home Automation Bot
-------------------------------------
A simulated smart home you control with your voice.
Uses SpeechRecognition (Google Web Speech API) to convert speech to text,
a simple command parser to interpret it, and an in-memory "home state"
to represent devices (lights, fan, AC).

Install dependencies:
    pip install SpeechRecognition pyaudio

Note: pyaudio can be tricky to install on some systems.
    - Windows: pip install pyaudio (usually works directly)
    - Mac: brew install portaudio && pip install pyaudio
    - Linux: sudo apt-get install portaudio19-dev && pip install pyaudio

If you don't have a working microphone setup, use the TEXT MODE fallback
below (type commands instead of speaking) by running:
    python voice_home_automation.py --text
"""

import sys
import re

# ---------------------------
# Simulated home state
# ---------------------------
home_state = {
    "living room light": False,
    "bedroom light": False,
    "fan": False,
    "ac": False,
}

DEVICE_ALIASES = {
    "living room light": ["living room light", "living light", "hall light"],
    "bedroom light": ["bedroom light", "bed light", "room light"],
    "fan": ["fan"],
    "ac": ["ac", "air conditioner", "aircon", "a c"],
}

ON_WORDS = ["on", "start", "turn on", "switch on", "activate"]
OFF_WORDS = ["off", "stop", "turn off", "switch off", "deactivate"]


def find_device(text):
    """Match spoken text to a known device using aliases."""
    text = text.lower()
    for device, aliases in DEVICE_ALIASES.items():
        for alias in aliases:
            if alias in text:
                return device
    return None


def find_action(text):
    """Determine whether the command means ON or OFF."""
    text = text.lower()
    for word in OFF_WORDS:
        if word in text:
            return False
    for word in ON_WORDS:
        if word in text:
            return True
    return None


def print_dashboard():
    print("\n--- Smart Home Status ---")
    for device, status in home_state.items():
        state_str = "ON " if status else "OFF"
        print(f"  [{state_str}] {device.title()}")
    print("--------------------------\n")


def process_command(text):
    """Parse a recognized command and update home_state accordingly."""
    if not text:
        return

    print(f"Heard: \"{text}\"")

    device = find_device(text)
    action = find_action(text)

    if device is None:
        print("Sorry, I didn't recognize a device in that command.")
        return
    if action is None:
        print("Sorry, I didn't catch whether to turn it on or off.")
        return

    home_state[device] = action
    print(f"OK -> {device.title()} turned {'ON' if action else 'OFF'}")
    print_dashboard()


def run_text_mode():
    print("Running in TEXT MODE. Type commands like:")
    print("  'turn on the fan', 'switch off bedroom light', 'exit'\n")
    print_dashboard()
    while True:
        text = input("Command> ").strip()
        if text.lower() in ("exit", "quit"):
            break
        process_command(text)


def run_voice_mode():
    import speech_recognition as sr

    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("Running in VOICE MODE. Say a command like 'turn on the fan'.")
    print("Say 'exit' or 'quit' to stop.\n")
    print_dashboard()

    while True:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening...")
            audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            print("Could not understand audio, try again.")
            continue
        except sr.RequestError as e:
            print(f"Speech recognition service error: {e}")
            continue

        if text.lower() in ("exit", "quit"):
            break

        process_command(text)


if __name__ == "__main__":
    if "--text" in sys.argv:
        run_text_mode()
    else:
        try:
            run_voice_mode()
        except Exception as e:
            print(f"Voice mode failed ({e}). Falling back to text mode.\n")
            run_text_mode()
