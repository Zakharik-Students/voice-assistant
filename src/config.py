import os
from openai import OpenAI
from dotenv import load_dotenv


CHAT_MODEL_NAME="deepseek-chat"
VOICE_MODEL_NAME="model_name" 
CHAT_MODEL_URL="https://api.deepseek.com"

load_dotenv()

def get_client():
    client = OpenAI(
        api_key=os.getenv("AI_API_KEY"),
        base_url=CHAT_MODEL_URL,
    )
    return client

