# brain/ai_engine.py
from tasks.app_automation import open_app, close_app
from tasks.web_ops import open_website, type_text, browser_command
import datetime

def process_query(query):
    query = query.lower()

    # Greeting
    if any(word in query for word in ["hello", "hi", "hey"]):
        return "Hello! Kaise ho?"

    # Time
    if "time" in query or "samay" in query:
        return datetime.datetime.now().strftime("Abhi time %I:%M %p hai")

    # Browser commands (back, forward, refresh, minimize, maximize)
    if any(word in query for word in ["back", "forward", "refresh", "minimize", "maximize"]):
        return browser_command(query)

    # Open + Search/Type in Browser
    if "open" in query:
        words = query.split()
        # check if "and" is in query -> multiple actions
        if "and" in words:
            app_index = words.index("open") + 1
            app_name = words[app_index]
            open_app(app_name)
            # check for "go to" or "type"
            if "go" in words and "to" in words:
                go_index = words.index("to") + 1
                url = words[go_index]
                open_website(url)
            if "type" in words:
                type_index = words.index("type") + 1
                text = " ".join(words[type_index:])
                type_text(text)
            return f"{query} execute kar diya"
        else:
            app_name = words[-1]
            return open_app(app_name)

    # Close App
    if "close" in query or "band" in query:
        app = query.split()[-1]
        return close_app(app)

    # Search only
    if "search" in query:
        search_text = query.replace("search", "").strip()
        open_website(f"https://www.google.com/search?q={search_text}")
        return f"{search_text} search kar raha hoon"

    return "Main command samajh raha hoon, lekin abhi seekh raha hoon."
