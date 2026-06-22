"""
TextToSpeech.py
-----------------
Offline text-to-speech using pyttsx3 (uses the OS's built-in voices,
no internet, no API).

IMPORTANT FIX: pyttsx3's engine can stop working after the first call
if reused across multiple speak() calls (a known issue, especially on
Windows). To avoid this, we create a fresh engine instance every time
speak() is called instead of reusing one global engine.

Prerequisite:
    pip install pyttsx3
    (On Linux you may also need: sudo apt install espeak)
"""

import pyttsx3

# Common female-voice name keywords across Windows/Mac/Linux TTS engines.
_FEMALE_VOICE_KEYWORDS = ["female", "zira", "samantha", "victoria", "susan", "karen", "moira"]


def _build_engine():
    """Creates and configures a brand-new TTS engine instance."""
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 1.0)

    voices = engine.getProperty('voices')
    selected_voice = None

    for voice in voices:
        if any(kw in voice.name.lower() for kw in _FEMALE_VOICE_KEYWORDS):
            selected_voice = voice.id
            break

    if selected_voice:
        engine.setProperty('voice', selected_voice)
    elif len(voices) > 1:
        engine.setProperty('voice', voices[1].id)

    return engine


def speak(text: str) -> None:
    """Speaks the given text out loud and blocks until finished."""
    print(f"Jarvis: {text}")
    engine = _build_engine()      # fresh engine every call, fixes the "only first line" bug
    engine.say(text)
    engine.runAndWait()
    engine.stop()                 # explicitly release the engine afterward


# Quick manual test: confirms multiple consecutive calls all work.
if __name__ == "__main__":
    speak("This is the first line.")
    speak("This is the second line.")
    speak("This is the third line, and if you can hear all three, the fix worked.")