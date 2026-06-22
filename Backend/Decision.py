"""
Decision.py
------------
This module figures out WHAT the user wants before deciding HOW to handle it.

Instead of sending every single sentence to the LLM (slow), we first do a
quick, cheap, rule-based check:
    - Does it match an automation command? (e.g. "open chrome")
    - Does it match a system command? (e.g. "volume up")
    - Otherwise -> treat it as general conversation and send to the LLM.

This mirrors how real assistants like Jarvis/Alexa work: a fast
classifier layer in front of the expensive language model.
"""

# Keywords mapped to categories. Easy to extend with more commands.
OPEN_KEYWORDS = ["open "]
CLOSE_KEYWORDS = ["close "]
VOLUME_UP_KEYWORDS = ["volume up", "increase volume"]
VOLUME_DOWN_KEYWORDS = ["volume down", "decrease volume"]
MUTE_KEYWORDS = ["mute"]
EXIT_KEYWORDS = ["exit", "quit", "shut down jarvis", "stop listening"]


def classify_command(text: str) -> dict:
    """
    Takes the raw recognized text and returns a dict describing the
    intended action:
        {"type": "open", "target": "chrome"}
        {"type": "volume_up"}
        {"type": "chat", "text": "<original text>"}
    """
    text_lower = text.lower().strip()

    # --- Exit command ---
    for kw in EXIT_KEYWORDS:
        if kw in text_lower:
            return {"type": "exit"}

    # --- Open app/website ---
    for kw in OPEN_KEYWORDS:
        if text_lower.startswith(kw):
            target = text_lower.replace(kw, "", 1).strip()
            return {"type": "open", "target": target}

    # --- Close app ---
    for kw in CLOSE_KEYWORDS:
        if text_lower.startswith(kw):
            target = text_lower.replace(kw, "", 1).strip()
            return {"type": "close", "target": target}

    # --- Volume controls ---
    for kw in VOLUME_UP_KEYWORDS:
        if kw in text_lower:
            return {"type": "volume_up"}

    for kw in VOLUME_DOWN_KEYWORDS:
        if kw in text_lower:
            return {"type": "volume_down"}

    for kw in MUTE_KEYWORDS:
        if kw in text_lower:
            return {"type": "mute"}

    # --- Default: general conversation, send to LLM ---
    return {"type": "chat", "text": text}


# Quick manual test
if __name__ == "__main__":
    tests = [
        "open chrome",
        "close notepad",
        "volume up",
        "mute",
        "what is the capital of france",
        "exit"
    ]
    for t in tests:
        print(t, "->", classify_command(t))
