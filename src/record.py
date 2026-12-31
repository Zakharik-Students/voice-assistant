import io
import wave
import numpy as np
import sounddevice as sd

# audio settings
SAMPLE_RATE = 16000
CHANNELS = 1


def get_record() -> bytes:
    stop_record = False
    frames = []

    def callback(indata, frame_count, time_info, status):
        frames.append(indata.copy())


    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="int16", 
        callback=callback
    ):
        user_inp = input()
        
        if user_inp.lower() == "q":
            stop_record = True

    audio_data = np.concatenate(frames, axis=0)
    
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio_data.tobytes())

    return buffer.getvalue(), stop_record
