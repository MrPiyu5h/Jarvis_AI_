import hashlib
from voice.voice_module import speak, voice_listener

STORED_PASSWORD_HASH = hashlib.sha256("Jarvis-2025".encode()).hexdigest()

def verify_password(spoken_password):
    return hashlib.sha256(spoken_password.encode()).hexdigest() == STORED_PASSWORD_HASH

def request_permission():
    speak("This action requires permission. Please say your password.")
    password = voice_listener(duration=5)
    if password and verify_password(password):
        speak("Permission granted.")
        return True
    else:
        speak("Wrong password. Permission denied.")
        return False
