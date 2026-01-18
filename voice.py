import sounddevice as sd
import numpy as np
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

        # Convert raw audio to 16-bit PCM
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
