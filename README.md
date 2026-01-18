
Leo Voice Assistant (Python)

A simple voice assistant built with Python, Vosk speech recognition, and pyttsx3 text-to-speech.
It listens to your PC microphone, recognizes speech in real-time, and responds with voice.

Features:
- Real-time speech recognition using Vosk.
- Text-to-speech responses with pyttsx3.
- Automatic microphone detection on your PC.
- Supports basic commands:
    - "hello" → assistant greets you.
    - "your name" → introduces itself.
    - "time" → tells the current time.
    - "exit" or "stop" → terminates the assistant.
- Handles unrecognized commands politely.

Requirements:
- Python 3.10+
- Windows OS
- Microphone access enabled
- Python packages: sounddevice, vosk, pyttsx3, numpy

Installation:
pip install sounddevice vosk pyttsx3 numpy

Setup:
1. Download Vosk English model from https://alphacephei.com/vosk/models
   and extract it to a folder, e.g., C:\Users\ESSA\Documents\my_models\vosk-en
2. Update model_path variable below if needed.
3. Ensure Windows microphone access is enabled for desktop apps.

Usage:
python voice.py
Speak supported commands. Say "exit" or "stop" to quit.

Troubleshooting:
- If microphone not found, run:
    import sounddevice as sd
    print(sd.query_devices())
- Ensure Vosk model path is correct.
- Ensure pyttsx3 TTS engine is working.

"""

import sounddevice as sd
import json
import pyttsx3
from vosk import Model, KaldiRecognizer
from datetime import datetime
import sys

# -------------------------
# Text-to-Speech setup
# -------------------------
engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# -------------------------
# Load Vosk model
# -------------------------
model_path = r"C:\Users\ESSA\Documents\my_models\vosk-en"  # change if needed
model = Model(model_path)
rec = KaldiRecognizer(model, 16000)

# -------------------------
# Select microphone automatically
# -------------------------
def get_input_device():
    devices = sd.query_devices()
    for i, dev in enumerate(devices):
        if dev['max_input_channels'] > 0:
            print(f"Using input device {i}: {dev['name']}")
            return i
    raise RuntimeError("No microphone found!")

mic_index = get_input_device()

# -------------------------
# Callback for real-time recognition
# -------------------------
def callback(indata, frames, time, status):
    try:
        if status:
            print("Status:", status)

         Convert raw audio to 16-bit PCM
        if rec.AcceptWaveform(indata):
            result = json.loads(rec.Result())
            text = result.get("text", "").lower()

            if text:
                print("You:", text)

                if "hello" in text:
                    speak("Hello, how can I help you?")

                elif "your name" in text:
                    speak("My name is Leo assistant")

                elif "time" in text:
                    speak("The time is " + datetime.now().strftime("%H:%M"))

                elif "exit" in text or "stop" in text:
                    speak("Goodbye")
                    sys.exit()

                else:
                    speak("Sorry, I don't understand")
    except Exception as e:
        print("Callback error:", e)

# -------------------------
# Start listening
# -------------------------
try:
    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        device=mic_index,
        callback=callback
    ):
        print("Listening… say 'exit' to stop")
        while True:
            sd.sleep(100)  # keeps the stream alive
except Exception as e:
    print("Error accessing microphone:", e)
✅ What this file does:

Contains the README as a docstring at the top.

Automatically selects your PC mic.

Listens for speech and responds via TTS.

Commands include "hello", "your name", "time", "exit"/"stop".

Handles microphone or callback errors gracefully.

If you want, I can also make a version that logs recognized words live in the console like a real-time transcription—it will look like a mini GUI in the terminal.

Do you want me to add that?








