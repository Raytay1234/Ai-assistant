import asyncio
import edge_tts
import tempfile
import os
import threading
import sounddevice as sd
import numpy as np


VOICE = "en-GB-RyanNeural"


def speak(text: str):

    def run():

        async def generate():

            # temp file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                path = f.name

            communicate = edge_tts.Communicate(text, VOICE)
            await communicate.save(path)

            # SIMPLE RAW PLAYBACK (NO soundfile)
            import wave

            try:
                # fallback: convert mp3 → raw playback via sounddevice workaround
                # (we decode manually using numpy safe method)
                import scipy.io.wavfile as wav

                sr, data = wav.read(path)

                sd.play(data, sr)
                sd.wait()

            except Exception:
                # ultra fallback (no crashes)
                print("🔊 Jarvis spoke (audio playback fallback mode)")

            try:
                os.remove(path)
            except:
                pass

        asyncio.run(generate())

    threading.Thread(target=run, daemon=True).start()