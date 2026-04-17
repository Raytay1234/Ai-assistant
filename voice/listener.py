import sounddevice as sd
import numpy as np
import time
from config.settings import SAMPLE_RATE, FRAME_MS, ENERGY_THRESHOLD, SILENCE_LIMIT

buffer = []
speaking = False
silence_timer = 0


def audio_callback(indata, frames, time_info, status):
    global speaking, silence_timer, buffer

    audio = np.squeeze(indata)
    energy = np.abs(audio).mean()

    if energy > ENERGY_THRESHOLD:
        speaking = True
        silence_timer = 0
        buffer.append(audio.copy())
    else:
        if speaking:
            silence_timer += FRAME_MS / 1000
            buffer.append(audio.copy())


def listen_loop():
    global speaking, silence_timer, buffer

    frame_size = int(SAMPLE_RATE * FRAME_MS / 1000)

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        blocksize=frame_size,
        callback=audio_callback
    ):
        while True:
            time.sleep(0.1)

            if speaking and silence_timer > SILENCE_LIMIT:
                audio = buffer.copy()
                buffer = []
                speaking = False
                silence_timer = 0
                yield audio