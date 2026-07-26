import datetime as dt
import json
import re
import threading
import time
import webbrowser
from pathlib import Path
from urllib.parse import quote_plus

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None

try:
    import speech_recognition as sr
except ImportError:
    sr = None


CUSTOM_COMMANDS_FILE = Path(__file__).with_name("custom_commands.json")


class VoiceAssistant:
    def __init__(self, text_mode=False):
        self.text_mode = text_mode or sr is None
        self.custom_commands = self.load_custom_commands()
        self.speaker = pyttsx3.init() if pyttsx3 else None

    def load_custom_commands(self):
        if not CUSTOM_COMMANDS_FILE.exists():
            return {}
        with CUSTOM_COMMANDS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)

    def speak(self, message):
        print(f"Assistant: {message}")
        if self.speaker:
            self.speaker.say(message)
            self.speaker.runAndWait()

    def listen(self):
        if self.text_mode:
            return input("You: ").strip().lower()

        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
            audio = recognizer.listen(source)

        try:
            return recognizer.recognize_google(audio).lower()
        except sr.UnknownValueError:
            self.speak("I did not understand that. Please repeat.")
        except sr.RequestError:
            self.speak("Speech recognition is unavailable right now.")
        return ""

    def handle(self, command):
        if not command:
            return True

        for phrase, response in self.custom_commands.items():
            if phrase.lower() in command:
                self.speak(response)
                return True

        if "hello" in command or "hi" in command:
            self.speak("Hello! I am ready to help.")
        elif "time" in command:
            self.speak(f"The time is {dt.datetime.now():%I:%M %p}.")
        elif "date" in command:
            self.speak(f"Today is {dt.datetime.now():%A, %d %B %Y}.")
        elif command.startswith("search ") or "search for" in command:
            topic = re.sub(r"^(please )?search( for)?", "", command).strip()
            if not topic:
                self.speak("What should I search for?")
                return True
            url = f"https://www.google.com/search?q={quote_plus(topic)}"
            webbrowser.open(url)
            self.speak(f"Searching the web for {topic}.")
        elif command.startswith("remind me in"):
            self.set_reminder(command)
        elif "help" in command:
            self.speak("Try hello, time, date, search for Python, remind me in 10 seconds, or exit.")
        elif "exit" in command or "quit" in command or "stop" in command:
            self.speak("Goodbye.")
            return False
        else:
            self.speak("I am not sure how to handle that yet. Please try another command.")
        return True

    def set_reminder(self, command):
        match = re.search(r"remind me in (\d+) (second|seconds|minute|minutes)", command)
        if not match:
            self.speak("Use a reminder like: remind me in 10 seconds.")
            return
        amount = int(match.group(1))
        unit = match.group(2)
        seconds = amount * 60 if "minute" in unit else amount
        self.speak(f"Reminder set for {amount} {unit}.")
        threading.Thread(target=self._reminder_worker, args=(seconds,), daemon=True).start()

    def _reminder_worker(self, seconds):
        time.sleep(seconds)
        self.speak("Reminder time is up.")

    def run(self):
        mode = "text" if self.text_mode else "voice"
        self.speak(f"Voice assistant started in {mode} mode. Say or type help for commands.")
        running = True
        while running:
            running = self.handle(self.listen())


if __name__ == "__main__":
    VoiceAssistant().run()
