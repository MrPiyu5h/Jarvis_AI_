# tasks/web_ops.py
import webbrowser
import pyautogui
import time

# Open URL in browser
def open_website(url):
    try:
        if not url.startswith("http"):
            url = "https://" + url
        webbrowser.open(url)
        time.sleep(3)  # wait for browser to load
        return f"{url} open kar diya"
    except Exception as e:
        print("Open Website ERROR:", e)
        return "Website open failed"

# Type text in current window
def type_text(text):
    try:
        pyautogui.write(text, interval=0.05)
        pyautogui.press("enter")
        return f"Typing: {text}"
    except Exception as e:
        print("Type Text ERROR:", e)
        return "Typing failed"

# Navigation commands
def browser_command(cmd):
    try:
        cmd = cmd.lower()
        if "back" in cmd:
            pyautogui.hotkey("alt", "left")
            return "Going back"
        elif "forward" in cmd:
            pyautogui.hotkey("alt", "right")
            return "Going forward"
        elif "refresh" in cmd:
            pyautogui.press("f5")
            return "Refreshing page"
        elif "minimize" in cmd:
            pyautogui.hotkey("win", "down")
            return "Minimizing window"
        elif "maximize" in cmd:
            pyautogui.hotkey("win", "up")
            return "Maximizing window"
        else:
            return "Unknown browser command"
    except Exception as e:
        print("Browser Command ERROR:", e)
        return "Browser command failed"
