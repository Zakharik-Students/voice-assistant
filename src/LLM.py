import os
from openai import OpenAI
from dotenv import load_dotenv
from config import CHAT_MODEL_NAME, CHAT_MODEL_URL

load_dotenv()


def request(client, text: str) -> str:
    
    response = client.chat.completions.create(
        model=CHAT_MODEL_NAME,
        messages=[
            {"role": "user", "content": text}
        ]
    )

    return response.choices[0].message.content
