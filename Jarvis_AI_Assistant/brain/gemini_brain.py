"""
from tasks.task_engine import execute_task
from voice.voice_module import speak
from memory.memory import remember, recall
from security.permission import request_permission

def process_command(command_text):
    cmd=command_text.lower()
    # Project Generation
    if "project" in cmd or "system" in cmd:
        if request_permission():
            words=cmd.split()
            try:proj_index=words.index("project");project_name=" ".join(words[:proj_index]).title()
            except: project_name="MCA Project"
            return execute_task("generate_project",{"project_name":project_name})
        else: return "Permission denied."
    # Messaging
    elif "message" in cmd or "whatsapp" in cmd:
        number=input("Enter number with country code: ")
        message=input("Enter message: ")
        return execute_task("send_message",{"number":number,"message":message})
    # App Automation
    elif "open" in cmd:
        app_path=input("Enter app path: ")
        return execute_task("open_app",{"path":app_path})
    elif "close" in cmd:
        process_name=input("Enter process name: ")
        return execute_task("close_app",{"process_name":process_name})
    elif "create file" in cmd:
        file_path=input("Enter file path: ")
        return execute_task("create_file",{"file_path":file_path})
    elif "delete file" in cmd:
        file_path=input("Enter file path: ")
        return execute_task("delete_file",{"file_path":file_path})
    # Remember / Recall
    elif "remember" in cmd:
        kv=cmd.replace("remember","").strip().split("as")
        if len(kv)==2: remember(kv[0].strip(),kv[1].strip()); return f"Remembered {kv[0].strip()}"
        else: return "Usage: Remember <thing> as <value>"
    elif "recall" in cmd:
        key=cmd.replace("recall","").strip(); val=recall(key)
        return f"{key} is {val}" if val else f"I don't remember {key}"
    elif "hello" in cmd: return "Hello! Kaise ho?"
    else: return execute_task("ai_chat",{"prompt":command_text})
"""

# brain/gemini_brain.py
# TEMPORARILY DISABLED
# Gemini API will be integrated later (paid version)

def gemini_response(prompt):
    return None
