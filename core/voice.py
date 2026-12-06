import asyncio
import edge_tts
import pygame
import os
import json
import time
from core.logger import logger

async def _generate_audio(text, output_file, voice):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)

def speak_text(text):
    try:
        # Read selected voice from settings
        voice = "en-IN-NeerjaNeural" # Default
        try:
            with open("config/settings.json", "r") as f:
                voice = json.load(f).get("voice", "en-IN-NeerjaNeural")
        except:
            pass

        output_file = "temp_speech.mp3"
        
        # If a previous file exists, delete it
        if os.path.exists(output_file):
            os.remove(output_file)
            
        asyncio.run(_generate_audio(text, output_file, voice))
        
        # WAIT for the file to be fully saved (fixes the corrupt mp3 error)
        time.sleep(0.5)
        
        if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
            pygame.mixer.init()
            pygame.mixer.music.load(output_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
                
            pygame.mixer.quit()
            os.remove(output_file)
        else:
            logger.error("Voice Error: Audio file was empty or not created.")
            
    except Exception as e:
        logger.error(f"Voice Error: {e}")