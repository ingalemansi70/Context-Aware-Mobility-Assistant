# voice.py - Hindi me bolne wala
from gtts import gTTS
import os
import time

def speak_hindi(text):
    print(f"Bol raha hu: {text}")
    try:
        tts = gTTS(text=text, lang='hi', slow=False)
        tts.save("speak.mp3")
        os.startfile("speak.mp3")
        time.sleep(4)
    except Exception as e:
        print(f"Voice me problem: {e}")