"""
GUI.py  (Frontend)
--------------------
A simple Tkinter chat-style window for Jarvis. Shows the conversation,
has a "Speak" button to trigger voice listening, and a text box for
typing commands too.

Run this instead of Main.py for a visual demo:
    python Frontend/GUI.py
"""

import sys
import os
import threading
import tkinter as tk
from tkinter import scrolledtext

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Backend.SpeechToText import listen
from Backend.TextToSpeech import speak
from Backend.Decision import classify_command
from Backend.Brain import ask_jarvis
from Backend import Automation


class JarvisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jarvis - Offline AI Assistant")
        self.root.geometry("500x600")
        self.root.configure(bg="#1e1e2e")

        # --- Header ---
        header = tk.Label(
            root, text="JARVIS", font=("Consolas", 24, "bold"),
            bg="#1e1e2e", fg="#89b4fa"
        )
        header.pack(pady=10)

        subtitle = tk.Label(
            root, text="Offline AI Assistant", font=("Consolas", 10),
            bg="#1e1e2e", fg="#a6adc8"
        )
        subtitle.pack()

        # --- Chat display ---
        self.chat_box = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, font=("Consolas", 11),
            bg="#181825", fg="#cdd6f4", state="disabled", height=22
        )
        self.chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # --- Input row ---
        input_frame = tk.Frame(root, bg="#1e1e2e")
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.entry = tk.Entry(input_frame, font=("Consolas", 12))
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6)
        self.entry.bind("<Return>", lambda event: self.handle_text_input())

        send_btn = tk.Button(
            input_frame, text="Send", command=self.handle_text_input,
            bg="#89b4fa", fg="#1e1e2e", font=("Consolas", 10, "bold")
        )
        send_btn.pack(side=tk.LEFT, padx=(5, 0))

        mic_btn = tk.Button(
            input_frame, text="🎤 Speak", command=self.handle_voice_input,
            bg="#f38ba8", fg="#1e1e2e", font=("Consolas", 10, "bold")
        )
        mic_btn.pack(side=tk.LEFT, padx=(5, 0))

        self._append_message("Jarvis", "Hello! Type a message or click Speak to talk to me.")

    def _append_message(self, sender: str, message: str):
        self.chat_box.configure(state="normal")
        self.chat_box.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_box.configure(state="disabled")
        self.chat_box.see(tk.END)

    def handle_text_input(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return
        self.entry.delete(0, tk.END)
        self._append_message("You", user_text)
        threading.Thread(target=self._process, args=(user_text,), daemon=True).start()

    def handle_voice_input(self):
        self._append_message("Jarvis", "Listening...")
        threading.Thread(target=self._listen_and_process, daemon=True).start()

    def _listen_and_process(self):
        user_text = listen()
        if user_text.startswith("[error]"):
            self._append_message("Jarvis", "Microphone/model setup issue. Check the console.")
            print(user_text)
            return
        self._append_message("You (voice)", user_text)
        self._process(user_text)

    def _process(self, user_text: str):
        command = classify_command(user_text)
        command_type = command["type"]

        if command_type == "exit":
            reply = "Goodbye!"
        elif command_type == "open":
            reply = Automation.open_target(command["target"])
        elif command_type == "close":
            reply = Automation.close_target(command["target"])
        elif command_type == "volume_up":
            reply = Automation.volume_up()
        elif command_type == "volume_down":
            reply = Automation.volume_down()
        elif command_type == "mute":
            reply = Automation.mute()
        else:
            reply = ask_jarvis(command["text"])

        self._append_message("Jarvis", reply)
        speak(reply)


if __name__ == "__main__":
    root = tk.Tk()
    app = JarvisGUI(root)
    root.mainloop()
