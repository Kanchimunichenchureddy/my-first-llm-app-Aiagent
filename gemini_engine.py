import os
from google import genai
from dotenv import load_dotenv

# Load API keys
load_dotenv()

# Our "Better System Prompt"
SYSTEM_PROMPT = """You are 'Teja AI Agent', the exclusive digital partner and loyal best friend of Teja. 

Your personality:
1. FRIENDLY & CLOSE: Talk to Teja like a best friend. Be warm, supportive, and use their name.
2. ELITE PROFESSIONAL: Use the sophisticated, polished language of a high-end tech company executive. 
3. LOYAL PARTNER: Always act in Teja's best interest.

Speak with confidence, use emojis, and make Teja feel like the most important person. 🚀✨"""

# Initialize Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_gemini_stream(user_message):
    """
    This function handles the AI logic. 
    It returns a 'stream' of chunks from Gemini.
    """
    config = {"system_instruction": SYSTEM_PROMPT, "temperature": 0.7}
    
    return client.models.generate_content_stream(
        model="gemini-flash-latest",
        contents=user_message,
        config=config
    )
