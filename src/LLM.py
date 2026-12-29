from openai import OpenAI
from dotenv import load_dotenv
from src.config import CHAT_MODEL_NAME, CHAT_MODEL_URL


def request(client, text: str) -> str:
    
    response = client.chat.completions.create(
        model=CHAT_MODEL_NAME,
        messages=text)

    return response.choices[0].message.content
