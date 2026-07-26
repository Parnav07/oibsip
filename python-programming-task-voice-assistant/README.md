# Task 1 - Voice Assistant

A Python voice assistant that accepts speech input when microphone dependencies are installed. If speech recognition is unavailable, it automatically falls back to text input so the project remains easy to demo.

## Features

- Greets the user when they say "hello".
- Tells the current time and date.
- Opens a browser search for a spoken or typed topic.
- Handles misunderstood or unsupported commands gracefully.
- Uses `pyttsx3` text-to-speech when available.
- Supports timed reminders.
- Loads custom responses from `custom_commands.json`.

## Setup

```bash
python -m pip install -r requirements.txt
python assistant.py
```

If `PyAudio` is difficult to install on Windows, run the script without the voice packages and use the text fallback.

## Example Commands

- `hello`
- `time`
- `date`
- `search for Python tutorials`
- `remind me in 10 seconds`
- `who are you`
- `exit`

## Privacy Note

Speech is processed through the installed speech recognition backend. The default recognizer uses Google's web speech service when microphone mode is active. Text fallback mode keeps typed commands local except for web searches opened in the browser.
