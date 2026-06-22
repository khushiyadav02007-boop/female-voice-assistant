"""
list_voices.py
---------------
Run this first to see what voices are installed on YOUR system.
Available voices differ by OS (Windows/Mac/Linux), so this lets you
pick the right index/id for a female voice on your machine.
"""

import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

print(f"Found {len(voices)} voice(s):\n")
for i, voice in enumerate(voices):
    print(f"Index {i}:")
    print(f"  Name: {voice.name}")
    print(f"  ID: {voice.id}")
    print(f"  Languages: {voice.languages}")
    print(f"  Gender: {getattr(voice, 'gender', 'not specified by driver')}")
    print()

print("---")
print("Tip: on Windows, index 0 is usually male (David) and index 1 is "
      "usually female (Zira). On Mac/Linux this varies more — check the "
      "'Name' field above for hints like 'female', 'Samantha', 'Zira', etc.")
