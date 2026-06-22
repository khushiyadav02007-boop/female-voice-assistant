"""
Main.py
--------
The entry point that ties everything together:
    1. Listen to the user's voice (SpeechToText)
    2. Classify what they want (Decision)
    3. Either run an automation action OR ask the LLM (Brain)
    4. Speak the response back (TextToSpeech)

This file is meant to be run directly:
    python Main.py
"""

import sys
import os

# Allow imports from the Backend folder regardless of where this is run from.
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Backend"))

from Backend.SpeechToText import listen
from Backend.TextToSpeech import speak
from Backend.Decision import classify_command
from Backend.Brain import ask_jarvis
from Backend import Automation


def handle_command(user_text: str) -> bool:
    """
    Processes a single piece of recognized text.
    Returns False if Jarvis should stop running, True otherwise.
    """
    command = classify_command(user_text)
    command_type = command["type"]

    if command_type == "exit":
        speak("Goodbye!")
        return False

    elif command_type == "open":
        result = Automation.open_target(command["target"])
        speak(result)

    elif command_type == "close":
        result = Automation.close_target(command["target"])
        speak(result)

    elif command_type == "volume_up":
        speak(Automation.volume_up())

    elif command_type == "volume_down":
        speak(Automation.volume_down())

    elif command_type == "mute":
        speak(Automation.mute())

    elif command_type == "chat":
        reply = ask_jarvis(command["text"])
        speak(reply)

    return True


def run_voice_mode():
    """Continuous voice loop: listen -> process -> respond."""
    speak("Jarvis is online. How can I help you?")
    running = True
    while running:
        try:
            user_text = listen()
            if user_text.startswith("[error]"):
                speak("There was a problem with the microphone setup.")
                print(user_text)
                break
            print(f"You said: {user_text}")
            running = handle_command(user_text)
        except KeyboardInterrupt:
            speak("Shutting down.")
            break


def run_text_mode():
    """Fallback text-based loop, useful for testing without a microphone."""
    speak("Jarvis text mode. Type 'exit' to quit.")
    running = True
    while running:
        user_text = input("You: ").lower().strip()
        running = handle_command(user_text)


if __name__ == "__main__":
    print("Choose mode:")
    print("1. Voice mode (microphone)")
    print("2. Text mode (keyboard)")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        run_voice_mode()
    else:
        run_text_mode()
