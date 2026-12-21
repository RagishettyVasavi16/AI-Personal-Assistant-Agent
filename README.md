# AI Personal Assistant Agent

A beginner-friendly Python AI agent powered by Google's Gemini API. It can answer questions and call Python tools to perform simple tasks.

## Features

- Conversational AI assistant using Gemini
- Tool calling for arithmetic calculations
- Save personal notes to a local JSON file
- Retrieve saved notes
- Conversation context during a session
- Clear conversation with `/clear`
- Safe arithmetic evaluator (does not use Python `eval`)
- API key loaded from an environment file

## Tech stack

- Python 3.10+
- Google Gen AI Python SDK (`google-genai`)
- Gemini API
- python-dotenv
- JSON

## Project structure

```text
AI-Personal-Assistant-Agent/
├── main.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup (Windows + VS Code)

1. Install Python 3.10 or newer.
2. Clone or download this repository and open its folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt:

   ```bat
   .venv\Scripts\activate.bat
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).
6. Copy `.env.example` to a new file named `.env`.
7. Open `.env` and replace the placeholder with your key:

   ```text
   GEMINI_API_KEY=put_your_real_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

8. Run the assistant:

   ```bash
   python main.py
   ```

## Example prompts

- `Explain Python functions with a simple example.`
- `Calculate 125 * 8 / 2.`
- `Remember that my project presentation is on Friday.`
- `Show my saved notes.`

## Commands

- `/help` - show examples
- `/clear` - reset the current conversation
- `/quit` - exit the assistant

## How it works

1. The user enters a message in the command line.
2. The application sends it to Gemini using the Google Gen AI SDK.
3. Gemini can decide whether to answer directly or call one of the Python tools.
4. The Python tool runs and returns a result.
5. Gemini uses that result to prepare the final response.

## Security

- Never commit your `.env` file or share your API key.
- `.env` is excluded through `.gitignore`.
- `notes.json` is local user data and is excluded from Git.
- The calculator only accepts basic arithmetic syntax and does not execute arbitrary Python code.

## Current limitations

- This is a command-line prototype.
- Notes are stored locally on the computer.
- Conversation context is reset when the program exits.
- An internet connection and a valid Gemini API key are required.

## Future improvements

- Add a web interface using Streamlit or FastAPI.
- Add more tools such as task lists and weather lookup.
- Add persistent conversation history.
- Add tests and structured logging.

## Author

R. Vasavi

Built as a learning project to practice Python, LLM integration, AI agent tool calling, and GitHub project documentation.
