# voice.py - Converts text to Hindi speech output
from gtts import gTTS
import os
import time

def speak_hindi(text):
    """
    Generates Hindi speech for the given text
    and plays it as audio output.
    """
    print(f"Speaking: {text}")
    try:
        tts = gTTS(text=text, lang='hi', slow=False)
        tts.save("speak.mp3")
        os.startfile("speak.mp3")
        time.sleep(4)
    except Exception as e:
        print(f"Voice output error: {e}")