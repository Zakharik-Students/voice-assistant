import sys
from src.config import get_client
from src.LLM import request
from src.record import get_record
from src.TTS import tts
from src.STT import stt


messages = [{"role": "system",
             "content": "answer so that it is convenient to listen"}]

client = get_client()

def main_loop():
    try:
        while True:
            user_input = input("Type any key to start record...")
            record = get_record()
            text = stt(record)
            print(">>>", text)
            messages.append({"role": "user", "content": text})
            response = request(client, messages)
            print(f"\nAI: {response}")
            tts(response)
            messages.append({"role": "assistant", "content": response}) 
    except KeyboardInterrupt:
        print("Ended...")
        sys.exit(0)
main_loop()
