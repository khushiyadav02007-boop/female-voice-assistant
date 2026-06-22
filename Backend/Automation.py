"""
Automation.py
--------------
Handles real actions on the computer: opening apps/websites, controlling
system volume, etc. Cross-platform where possible (Windows/Mac/Linux).
"""

import os
import sys
import subprocess
import webbrowser

# Common app name -> how to launch it, per OS.
# Extend this dictionary with your own frequently used apps.
APP_COMMANDS = {
    "windows": {
        "chrome": "start chrome",
        "notepad": "start notepad",
        "calculator": "start calc",
        "file explorer": "start explorer",
        "settings": "start ms-settings:",
    },
    "darwin": {  # macOS
        "chrome": "open -a 'Google Chrome'",
        "notepad": "open -a TextEdit",
        "calculator": "open -a Calculator",
        "file explorer": "open .",
        "settings": "open -a 'System Settings'",
    },
    "linux": {
        "chrome": "google-chrome",
        "notepad": "gedit",
        "calculator": "gnome-calculator",
        "file explorer": "nautilus .",
        "settings": "gnome-control-center",
    },
}

# Websites that should open in the browser instead of being treated as apps.
WEBSITES = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
}


def get_platform() -> str:
    if sys.platform.startswith("win"):
        return "windows"
    elif sys.platform.startswith("darwin"):
        return "darwin"
    else:
        return "linux"


def open_target(target: str) -> str:
    """
    Opens an app or website based on the target name.
    Returns a string describing what happened (used for spoken feedback).
    """
    target = target.lower().strip()
    platform = get_platform()

    # Check websites first
    if target in WEBSITES:
        webbrowser.open(WEBSITES[target])
        return f"Opening {target}."

    # Check known apps for this OS
    app_dict = APP_COMMANDS.get(platform, {})
    if target in app_dict:
        try:
            os.system(app_dict[target])
            return f"Opening {target}."
        except Exception as e:
            return f"I couldn't open {target}: {e}"

    # Fallback: try opening it as a generic website search
    webbrowser.open(f"https://www.google.com/search?q={target}")
    return f"I didn't recognize '{target}' as an app, so I searched it on Google instead."


def close_target(target: str) -> str:
    """
    Attempts to close a running application by process name.
    NOTE: this is best-effort and works most reliably on Windows.
    """
    target = target.lower().strip()
    platform = get_platform()

    process_map = {
        "chrome": "chrome.exe" if platform == "windows" else "Google Chrome",
        "notepad": "notepad.exe" if platform == "windows" else "TextEdit",
        "calculator": "calculator.exe" if platform == "windows" else "Calculator",
    }

    process_name = process_map.get(target, target)

    try:
        if platform == "windows":
            subprocess.run(["taskkill", "/f", "/im", process_name], check=False)
        elif platform == "darwin":
            subprocess.run(["osascript", "-e", f'quit app "{process_name}"'], check=False)
        else:
            subprocess.run(["pkill", "-f", process_name], check=False)
        return f"Closing {target}."
    except Exception as e:
        return f"I couldn't close {target}: {e}"


def volume_up() -> str:
    platform = get_platform()
    if platform == "windows":
        # Requires no extra dependency: simulate the volume-up key.
        import ctypes
        for _ in range(5):
            ctypes.windll.user32.keybd_event(0xAF, 0, 0, 0)  # VK_VOLUME_UP
        return "Volume increased."
    elif platform == "darwin":
        os.system("osascript -e 'set volume output volume (output volume of (get volume settings) + 10)'")
        return "Volume increased."
    else:
        os.system("amixer -D pulse sset Master 10%+")
        return "Volume increased."


def volume_down() -> str:
    platform = get_platform()
    if platform == "windows":
        import ctypes
        for _ in range(5):
            ctypes.windll.user32.keybd_event(0xAE, 0, 0, 0)  # VK_VOLUME_DOWN
        return "Volume decreased."
    elif platform == "darwin":
        os.system("osascript -e 'set volume output volume (output volume of (get volume settings) - 10)'")
        return "Volume decreased."
    else:
        os.system("amixer -D pulse sset Master 10%-")
        return "Volume decreased."


def mute() -> str:
    platform = get_platform()
    if platform == "windows":
        import ctypes
        ctypes.windll.user32.keybd_event(0xAD, 0, 0, 0)  # VK_VOLUME_MUTE
        return "Muted."
    elif platform == "darwin":
        os.system("osascript -e 'set volume with output muted'")
        return "Muted."
    else:
        os.system("amixer -D pulse sset Master mute")
        return "Muted."
