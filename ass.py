import os
import time
import  pyttsx3
import speech_recognition as sr
from gtts import gTTS
from datetime import datetime

engine = pyttsx3.init()

"""
def speak(text):
    engine.say(text)
    engine.runAndWait()
    tts = gTTS(text=text, lang='en')
    filename = "voice.mp3"
    tts.save(filename)
    
speak("Hello, mister 'Joshua Bassey Harry' how can I help you?")

def speak(text):
    engine.say(text)
    engine.runAndWait()
name = input("Enter your name: ")
speak(f"Nice to meet you, {name}!")
""
def speak(text):
    engine.say(text)
    engine.runAndWait()
while True:
    command = input("you:").lower()
    if command == "hello":
        speak("Hello there!")
    elif command == "what is your name?":
        speak("I am a simple voice assistant.")
    elif command == "exit":
        speak("Goodbye!")
        
        break
    else:
        speak("I'm sorry, I didn't understand that.")
        """
        
def speak(text):
    engine.say(text)
    engine.runAndWait()
command = input("you:").lower()
if "time" in command:
    current_time = datetime.now().strftime("%H:%M")
    speak(f"The current time is {current_time}")
