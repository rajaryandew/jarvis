import os

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

from dotenv import load_dotenv

load_dotenv()

import speech_recognition as sr
import time

from ai import ask_ai
from speak import *

r = sr.Recognizer()
r.pause_threshold = 1
source = sr.Microphone()


def generateSpeech(data: str):
    response: str = ask_ai(data)
    if not response:
        return
    print(response)
    speak(response)


def callback(r, audio):
    try:
        data: str = r.recognize_google(audio).lower()
        print("processing...")

        generateSpeech(data)

    except sr.UnknownValueError:
        pass
    except sr.RequestError as e:
        print("something went wrong", e)


# obtain audio from the microphone
print("Adjusting, waitt.....")
with source:
    r.adjust_for_ambient_noise(source, 2)
print("Say something!")
stop_listening = r.listen_in_background(source, callback)


while True:
    time.sleep(0.1)
