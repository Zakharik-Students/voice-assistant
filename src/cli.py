import sys
from src.interface import start_mess, ai_mess, user_mess, separate
from src.interface import record_mess, recording_mess, end_mess, empty_mess
from macbook_ai._exceptions import RecognitionError
from src.config import get_client
from src.LLM import request
from src.record import get_record
from src.TTS import tts
from src.STT import stt


messages = [{"role": "system",
             "content": "answer so that it is convenient to listen"}]

client = get_client()

def main():
    start_mess()
    try:
        while True:
            record_mess()
            input()
            recording_mess()
            record, record_stop = get_record()
            if record_stop:
                continue
            try:
                text = stt(record)
            except RecognitionError:
                empty_mess()
                sys.exit(1)
            user_mess(text)
            messages.append({"role": "user", "content": text})
            response = request(client, messages)
            ai_mess(response)
            tts(response)
            messages.append({"role": "assistant", "content": response}) 
            separate()
    except KeyboardInterrupt:
        end_mess()
        sys.exit(0)
