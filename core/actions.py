import os
import webbrowser
import psutil
from core.logger import logger
from plyer import notification
from datetime import datetime, timedelta
import threading
import time

def handle_system_command(text):
    """Checks if the user is asking a PC command instead of a chat."""
    text_lower = text.lower()
    
    # 1. Open Apps
    if text_lower.startswith("open "):
        app = text_lower.replace("open ", "").strip()
        logger.info(f"System Action: Opening {app}")
        os.system(f"start {app}")
        return f"Opening {app} for you."
        
    # 2. System Stats
    elif "system status" in text_lower or "cpu usage" in text_lower:
        cpu = psutil.cpu_percent()
        mem = psutil.virtual_memory().percent
        return f"System Status: CPU is at {cpu}%, Memory is at {mem}%."
        
    # 3. Web Search
    elif text_lower.startswith("search for ") or text_lower.startswith("google "):
        query = text_lower.replace("search for ", "").replace("google ", "").strip()
        logger.info(f"System Action: Searching web for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching the web for {query}."
        
    return None # If it's not a system command, return None so the AI handles it

def set_reminder(minutes, message):
    def reminder_thread():
        time.sleep(minutes * 60)
        notification.notify(
            title="Maitu AI Reminder",
            message=message,
            app_name="Maitu AI",
            timeout=10
        )
    threading.Thread(target=reminder_thread, daemon=True).start()
    return f"I have set a reminder for {minutes} minutes from now."