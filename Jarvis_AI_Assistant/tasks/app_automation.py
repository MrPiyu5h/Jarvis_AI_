# tasks/app_automation.py
import os
import subprocess
import platform
import webbrowser
import time

# Open app (works on Windows)
def open_app(app_name):
    try:
        app_name = app_name.lower()
        system = platform.system()

        if system == "Windows":
            # Common apps mapping
            apps = {
                "chrome": "chrome",
                "brave": "brave",
                "notepad": "notepad",
                "calculator": "calc",
                "edge": "msedge",
                "firefox": "firefox"
            }
            exe = apps.get(app_name, app_name)  # fallback to typed name
            # Check if app_name contains "http" or "www", open in browser
            if app_name.startswith("http") or app_name.startswith("www"):
                webbrowser.open(app_name)
            else:
                subprocess.Popen(exe)
        else:
            return "Currently only Windows supported"

        time.sleep(2)  # wait a bit to ensure app opens
        return f"{app_name} khol diya"

    except Exception as e:
        print("Open App ERROR:", e)
        return f"{app_name} open failed"

# Close app
def close_app(app_name):
    try:
        app_name = app_name.lower()
        system = platform.system()

        if system == "Windows":
            # Map common apps to executable names
            apps = {
                "chrome": "chrome",
                "brave": "brave",
                "notepad": "notepad",
                "calculator": "calc",
                "edge": "msedge",
                "firefox": "firefox"
            }
            exe = apps.get(app_name, app_name)
            os.system(f"taskkill /f /im {exe}.exe")
        else:
            return "Currently only Windows supported"

        return f"{app_name} band kar diya"

    except Exception as e:
        print("Close App ERROR:", e)
        return f"{app_name} close failed"
