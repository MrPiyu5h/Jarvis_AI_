import json, os
CONFIG_PATH = "config/config.json"

def load_memory():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH,"r") as f:
            return json.load(f)
    return {}

def save_memory(data):
    os.makedirs("config", exist_ok=True)
    with open(CONFIG_PATH,"w") as f:
        json.dump(data,f,indent=4)

memory = load_memory()

def remember(key,value):
    memory[key]=value
    save_memory(memory)

def recall(key):
    return memory.get(key,None)
