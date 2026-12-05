import subprocess

from gtts import gTTS
import pygame
from io import BytesIO
import threading

from speech_recognition import tempfile

mixer = pygame.mixer

mixer.init(frequency=44100, channels=2, buffer=512)


def speak(text):
    fp = BytesIO()
    tts = gTTS(text)
    tts.write_to_fp(fp)
    fp.seek(0)

    with tempfile.NamedTemporaryFile(suffix=".mp3") as file:
        file.write(fp.getvalue())
        file.flush()

        subprocess.run(["mpv", "--no-video", "--really-quiet", file.name], check=True)


def speak_async(text):
    threading.Thread(target=speak, args=(text,)).start()
