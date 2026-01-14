from tasks.project_generator import generate_project
from tasks.messaging import send_whatsapp_message
from tasks.app_automation import open_app, close_app, create_file, delete_file
from brain.ai_engine import chat_with_ai

def execute_task(action,params):
    if action=="generate_project": return generate_project(params.get("project_name","MCA Project"))
    elif action=="send_message": return send_whatsapp_message(params["number"],params["message"])
    elif action=="open_app": return open_app(params["path"])
    elif action=="close_app": return close_app(params["process_name"])
    elif action=="create_file": return create_file(params["file_path"])
    elif action=="delete_file": return delete_file(params["file_path"])
    elif action=="ai_chat": return chat_with_ai(params["prompt"])
    else: return "Task not recognized."
