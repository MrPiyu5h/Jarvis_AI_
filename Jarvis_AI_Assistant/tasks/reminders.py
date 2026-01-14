import schedule, time
from voice.voice_module import speak

def set_reminder(message, hour, minute):
    def job(): speak(f"Reminder: {message}")
    schedule.every().day.at(f"{hour:02d}:{minute:02d}").do(job)
    speak(f"Reminder set at {hour}:{minute} - {message}")
    while True: schedule.run_pending(); time.sleep(1)
