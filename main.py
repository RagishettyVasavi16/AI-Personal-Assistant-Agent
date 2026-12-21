"""AI Personal Assistant Agent - Gemini-powered CLI assistant."""
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import calculate, save_note, list_notes

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise SystemExit(
        "Missing GEMINI_API_KEY. Copy .env.example to .env and add your API key."
    )

client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTIONS = """
You are a helpful personal assistant.
Be friendly, clear, and concise.
Use the calculate tool for arithmetic instead of guessing.
Use save_note when the user explicitly asks you to remember or save something.
Use list_notes when the user asks what notes have been saved.
Never claim a note was saved unless the tool confirms it.
If a request needs information you do not have, say so.
"""

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTIONS,
        tools=[calculate, save_note, list_notes],
        temperature=0.3,
    ),
)

def main():
    print("\n" + "=" * 58)
    print("       AI PERSONAL ASSISTANT AGENT")
    print("=" * 58)
    print("Ask questions, calculate, or save notes.")
    print("Commands: /help  /clear  /quit")
    print("-" * 58)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAssistant: Goodbye!")
            break

        if not user_input:
            continue

        command = user_input.lower()
        if command in {"/quit", "/exit"}:
            print("Assistant: Goodbye!")
            break
        if command == "/help":
            print(
                "\nAssistant: I can answer questions, calculate expressions, "
                "save notes, and show saved notes.\n"
                "Examples:\n"
                "- Explain Python functions.\n"
                "- Calculate 125 * 8 / 2.\n"
                "- Remember that my project deadline is Friday.\n"
                "- Show my saved notes.\n"
                "- Type /clear to reset this conversation or /quit to exit."
            )
            continue
        if command == "/clear":
            chat = client.chats.create(
                model=MODEL,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTIONS,
                    tools=[calculate, save_note, list_notes],
                    temperature=0.3,
                ),
            )
            print("Assistant: Conversation context cleared.")
            continue

        try:
            response = chat.send_message(user_input)
            answer = response.text or "I couldn't generate a text response. Please try again."
            print(f"\nAssistant: {answer}")
        except Exception as exc:
            print(f"\nAssistant: Something went wrong: {exc}")
            print("Check your internet connection, API key, and model setting.")

if __name__ == "__main__":
    main()
