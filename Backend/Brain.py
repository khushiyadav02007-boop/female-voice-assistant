"""
Brain.py  (Cohere API Version)
----------------------------------
Uses Cohere's API for real, open-ended conversational AI.
"""

import os
import cohere
from dotenv import dotenv_values

# Load environment variables from the .env file in the project root.
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_env_vars = dotenv_values(os.path.join(_PROJECT_ROOT, ".env"))
API_KEY = _env_vars.get("CohereAPIKey")

if not API_KEY:
    print("[warning] CohereAPIKey not found in .env file. "
          "Brain.py will return error messages until it's set.")

co = cohere.Client(api_key=API_KEY) if API_KEY else None

MODEL_NAME = "command-r-08-2024"

chat_history = []

SYSTEM_PREAMBLE = (
    "You are Jarvis, a helpful and concise personal voice assistant. "
    "Keep answers short (2-3 sentences) and conversational, since your "
    "replies will be spoken aloud."
)


def ask_jarvis(user_text: str) -> str:
    if not co:
        return ("I can't reach the AI model because no Cohere API key was "
                "found. Please add CohereAPIKey to your .env file.")

    try:
        response = co.chat(
            model=MODEL_NAME,
            message=user_text,
            preamble=SYSTEM_PREAMBLE,
            chat_history=chat_history,
            temperature=0.7,
        )

        reply = response.text.strip()

        chat_history.append({"role": "USER", "message": user_text})
        chat_history.append({"role": "CHATBOT", "message": reply})

        return reply

    except cohere.errors.UnauthorizedError:
        return "My API key seems invalid. Please double-check your .env file."
    except Exception as e:
        return f"Something went wrong while thinking: {e}"


if __name__ == "__main__":
    print("Jarvis (Cohere) test mode. Type 'quit' to exit.")
    while True:
        text = input("You: ")
        if text.lower() == "quit":
            break
        print("Jarvis:", ask_jarvis(text))