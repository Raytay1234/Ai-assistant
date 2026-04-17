# Jarvis Co-Pilot

A simple Iron Man-inspired assistant for Windows.

## Features
- Voice and text-based command input
- Time and date responses
- Open websites
- Google search
- Save quick notes
- Conversational AI responses using OpenAI GPT

## Setup
1. Activate your Python environment:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Add your OpenAI API key to `config.json`:
   ```json
   {
     "openai_api_key": "your-api-key-here",
     "model": "gpt-3.5-turbo"
   }
   ```

## Run
```powershell
python Jarvis.py
```

## Example Commands
- `time`
- `date`
- `open youtube.com`
- `search artificial intelligence`
- `note remember to review the code`
- `help`
- `exit`
- Any free-form question: "What's the weather today?" or "Tell me a joke"

## Notes
- If OpenAI is not configured, Jarvis will respond with a fallback message for unknown commands.
- Voice input requires a microphone and SpeechRecognition library.
