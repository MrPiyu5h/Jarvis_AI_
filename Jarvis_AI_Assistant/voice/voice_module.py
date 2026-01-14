import speech_recognition as sr
import pyttsx3
import threading

engine = pyttsx3.init()
engine.setProperty("rate", 170)

recognizer = sr.Recognizer()
mic = sr.Microphone()

def speak(text):
    def run():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()

def listen():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("🎤 Listening...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command
    except:
        return ""
