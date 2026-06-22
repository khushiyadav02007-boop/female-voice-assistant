# Jarvis-Lite — Offline AI Voice Assistant

A fully offline, voice-controlled personal assistant inspired by Iron Man's
Jarvis. Runs entirely on your local machine — no API keys, no internet
required after setup, no usage costs.

## Features
- 🎙️ **Offline speech recognition** (Vosk) — understands spoken commands without internet
- 🔊 **Offline text-to-speech** (pyttsx3) — speaks responses back to you
- 🧠 **Local LLM brain** (Ollama + Llama 3.2) — handles open-ended conversation
- ⚙️ **Automation** — opens apps/websites, controls system volume
- 🖥️ **Simple GUI** (Tkinter) — chat-style window, click-to-speak

## Architecture
```
jarvis-lite/
├── Backend/
│   ├── Brain.py            # Talks to local LLM (Ollama) for general chat
│   ├── Decision.py         # Classifies intent: command vs. chat
│   ├── Automation.py       # Opens apps/websites, system controls
│   ├── SpeechToText.py     # Offline mic -> text (Vosk)
│   └── TextToSpeech.py     # Offline text -> speech (pyttsx3)
├── Frontend/
│   └── GUI.py              # Tkinter chat window
├── Data/
│   └── (Vosk model goes here)
├── Main.py                 # CLI entry point (voice or text mode)
└── Requirements.txt
```

**Flow:** Mic input → Vosk transcribes to text → Decision.py checks if it's
a known command (open/close/volume) → if not, sends to the local LLM via
Brain.py → response is spoken aloud via pyttsx3.

This mirrors how production voice assistants are structured: a fast,
rule-based intent classifier in front of an expensive language model call,
so you're not hitting the LLM for simple commands.

## Setup

### 1. Install Python dependencies
```bash
pip install -r Requirements.txt
```

### 2. Install Ollama (the local LLM engine)
- Download from https://ollama.com and install it
- Pull a small, fast model:
```bash
ollama pull llama3.2
```
- Ollama runs a local server automatically on `http://localhost:11434`

### 3. Download the offline speech recognition model
- Go to https://alphacephei.com/vosk/models
- Download `vosk-model-small-en-us-0.15` (about 40MB)
- Unzip it and place the folder inside `Data/`, so you have:
  ```
  jarvis-lite/Data/vosk-model-small-en-us-0.15/
  ```

### 4. Run it
**GUI mode (recommended for demos):**
```bash
python Frontend/GUI.py
```

**Command-line mode:**
```bash
python Main.py
```

## Example commands
- "Open chrome"
- "Open youtube"
- "Volume up" / "Volume down" / "Mute"
- "What's the capital of France?" (routed to the local LLM)
- "Exit"

## Possible resume bullet points
- Built a fully offline voice assistant in Python integrating a local LLM
  (Ollama), offline speech recognition (Vosk), and offline text-to-speech
  (pyttsx3), with zero reliance on paid APIs.
- Designed a two-layer intent classification system that routes simple
  commands to local automation handlers and complex queries to an LLM,
  reducing unnecessary model calls.
- Implemented cross-platform system automation (Windows/macOS/Linux) for
  opening applications and controlling system volume.
- Built a multithreaded Tkinter GUI to keep the interface responsive while
  speech recognition and LLM inference run in the background.

## Future improvements (good talking points in interviews)
- Add wake-word detection (e.g. "Hey Jarvis") using Porcupine or openWakeWord
- Persist conversation history to disk so context survives restarts
- Add more automation skills (file search, reminders, calendar)
- Swap Tkinter for a web-based frontend (Flask + React) for a more
  polished UI
