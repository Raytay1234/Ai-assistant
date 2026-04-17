import time
import numpy as np
import sounddevice as sd
from voice.transcriber import transcribe
from config.settings import SAMPLE_RATE, FRAME_MS

WAKE_WORDS = ["jarvis", "hey jarvis"]

buffer = []


def detect(text):
    text = text.lower()
    return any(w in text for w in WAKE_WORDS)


def listen_for_wake_word():
    print("🎧 Listening for wake word...")

    frame_size = int(SAMPLE_RATE * FRAME_MS / 1000)

    def callback(indata, frames, time_info, status):
        buffer.append(indata.copy())

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        blocksize=frame_size,
        callback=callback
    ):
        while True:
            time.sleep(1)

            if len(buffer) < 10:
                continue

            audio = np.concatenate(buffer[-20:])
            buffer.clear()

            try:
                text = transcribe(audio)

                if text:
                    print("👂 Heard:", text)

                    if detect(text):
                        print("✅ Wake detected")
                        return

            except Exception as e:
                print("Wake error:", e)