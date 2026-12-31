import tempfile

from macbook_ai.stt import SpeechRecognizer

recognizer = SpeechRecognizer()
recognizer.request_authorization()


def stt(audio_bytes: bytes) -> str:
    with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
        tmp.write(audio_bytes)
        tmp.flush()

        return recognizer.recognize_file(tmp.name)
        

