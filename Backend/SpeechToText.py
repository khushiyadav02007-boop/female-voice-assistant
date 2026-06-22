"""
SpeechToText.py
----------------
Offline speech recognition using Vosk (no internet needed, unlike
Google Speech Recognition).

Prerequisite (one-time, manual):
    1. pip install vosk sounddevice
    2. Download a small Vosk model (e.g. 'vosk-model-small-en-us-0.15')
       from https://alphacephei.com/vosk/models
    3. Unzip it into the Data/ folder so the path below resolves correctly:
       jarvis-lite/Data/vosk-model-small-en-us-0.15/
"""

import os
import json
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# Path to the unzipped Vosk model folder.
MODEL_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "Data", "vosk-model-small-en-us-0.15"
)

SAMPLE_RATE = 16000

_audio_queue = queue.Queue()


def _audio_callback(indata, frames, time, status):
    """Pushes raw microphone audio into the queue for Vosk to process."""
    _audio_queue.put(bytes(indata))


def listen() -> str:
    """
    Listens to the microphone until a pause in speech is detected,
    then returns the recognized text as a lowercase string.
    """
    if not os.path.exists(MODEL_PATH):
        return ("[error] Vosk model not found. Download it from "
                "https://alphacephei.com/vosk/models and place it at: "
                f"{MODEL_PATH}")

    model = Model(MODEL_PATH)
    recognizer = KaldiRecognizer(model, SAMPLE_RATE)

    with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=8000,
                            dtype='int16', channels=1,
                            callback=_audio_callback):
        print("Listening... (speak now)")
        while True:
            data = _audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "").strip()
                if text:
                    return text.lower()


# Quick manual test: run this file directly and speak into your mic.
if __name__ == "__main__":
    print("Say something:")
    print("You said:", listen())
