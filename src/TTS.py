import subprocess

def tts(text: str) -> None:
    subprocess.run(["say", text])


