import os, datetime

LOG_FILE="logs/jarvis.log"

def log(message):
    os.makedirs("logs",exist_ok=True)
    with open(LOG_FILE,"a") as f:
        f.write(f"{datetime.datetime.now()} : {message}\n")
