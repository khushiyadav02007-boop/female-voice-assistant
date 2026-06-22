"""
female_voice_assistant.py
----------------------------
A simple voice assistant that speaks using a FEMALE voice.

How it works:
- pyttsx3 uses your OS's built-in text-to-speech voices.
- Most systems have at least one male and one female voice installed.
- This script auto-detects a female voice by checking the voice name
  for common female-voice keywords, and falls back gracefully if none
  is found.

Install:
    pip install pyttsx3
    (Linux only, also run: sudo apt install espeak)
"""

import pyttsx3

# Keywords commonly found in female voice names across Windows/Mac/Linux.
FEMALE_VOICE_KEYWORDS = ["female", "zira", "samantha", "victoria", "susan", "karen", "moira"]


def init_engine():
    """Initializes the TTS engine and selects a female voice if available."""
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 1.0)

    voices = engine.getProperty('voices')
    selected_voice = None

    # Try to find a voice whose name matches known female voice keywords.
    for voice in voices:
        voice_name_lower = voice.name.lower()
        if any(keyword in voice_name_lower for keyword in FEMALE_VOICE_KEYWORDS):
            selected_voice = voice.id
            break

    if selected_voice:
        engine.setProperty('voice', selected_voice)
        print(f"Using female voice: found a match.")
    else:
        # Fallback: on many systems (esp. Windows), index 1 is female.
        if len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
            print("No explicit female voice name matched — using voice index 1 as a fallback.")
        else:
            print("Only one voice found on this system — using default. "
                  "Run list_voices.py to see what's installed.")

    return engine


def speak(engine, text: str):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


if __name__ == "__main__":
    engine = init_engine()
    speak(engine, "Hello, I am your assistant. I am now speaking with a female voice.")

    print("\nType a message and I'll speak it back. Type 'exit' to quit.")
    while True:
        text = input("You: ").strip()
        if text.lower() == "exit":
            speak(engine, "Goodbye!")
            break
        speak(engine, text)
