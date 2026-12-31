import os
from openai import OpenAI
from dotenv import load_dotenv

# about AI
CHAT_MODEL_NAME="deepseek-chat"
CHAT_MODEL_URL="https://api.deepseek.com"


# AI connect
load_dotenv()

def get_client():
    client = OpenAI(
        api_key=os.getenv("AI_API_KEY"),
        base_url=CHAT_MODEL_URL,
    )
    return client


# record settings
SAMPLE_RATE = 16000
CHANNELS = 1
