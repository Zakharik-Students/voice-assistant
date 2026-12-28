import wave
import numpy as np
import sounddevice as sd

# audio settings
SAMPLE_RATE = 16000
CHANNELS = 1
OUTPUT_FILE = "output.wav"

frames = []

def callback(indata, frame_count, time_info, status):
    frames.append(indata.copy())


def get_record() -> None:
    with sd.InputStream(samplerate=SAMPLE_RATE,
                        channels=CHANNELS,
                        dtype="int16", 
                        callback=callback):
        input("Recording... Press enter to stop. \n")

    audio_data = np.concatenate(frames, axis=0)

    with wave.open(OUTPUT_FILE, "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio_data.tobytes())
