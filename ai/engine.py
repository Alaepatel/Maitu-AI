import json
import os
from google import genai
from google.genai import types 
from core.logger import logger
from core.database import get_all_memories, get_all_projects

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "settings.json")

class AIEngine:
    def __init__(self):
        self.gemini_client = None
        self.load_config()
        self.doc_context = ""

    def load_config(self):
        try:
            with open(CONFIG_PATH, "r") as f:
                config = json.load(f)
                self.api_key = config.get("api_key")
                self.user_name = config.get("user_name", "Alae")
                self.ai_name = config.get("ai_name", "Maitu")
                
            if self.api_key and self.api_key != "PASTE_YOUR_GEMINI_API_KEY_HERE":
                self.gemini_client = genai.Client(
                    api_key=self.api_key,
                    http_options=types.HttpOptions(timeout=20000) 
                )
        except Exception as e:
            logger.error(f"Error loading AI engine: {e}")

    def _get_system_prompt(self):
        memories = get_all_memories()
        mem_text = "\n".join([f"- {m.fact}" for m in memories]) if memories else "None"
        
        return f"""You are {self.ai_name}, a smart female assistant. Your user's name is {self.user_name}. 
You MUST ALWAYS reply in English. Keep answers short and direct.
Facts you remember: {mem_text}
{self.doc_context}
"""

    def send_message(self, text):
        if not self.gemini_client:
            return "System: Please check your internet and API key."

        try:
            response = self.gemini_client.models.generate_content(
                model='models/gemini-3.8-flash',
                contents=f"{self._get_system_prompt()}\nUser: {text}"
            )
            return response.text if response.text else "I couldn't generate a response."
        except Exception as e:
            logger.error(f"AI Error: {e}")
            return "Sorry, the AI servers are busy right now. Please try again."