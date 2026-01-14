import pywhatkit
from voice.voice_module import speak
import datetime

def send_whatsapp_message(number,message,hour=None,minute=None):
    now=datetime.datetime.now()
    if hour is None or minute is None:
        hour=now.hour
        minute=(now.minute+1)%60
    try:
        pywhatkit.sendwhatmsg(number,message,hour,minute)
        speak(f"Message to {number} scheduled successfully.")
        return True
    except Exception as e:
        speak("Error sending message.")
        return False
