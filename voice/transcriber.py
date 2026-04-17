import numpy as np
from faster_whisper import WhisperModel
from config.settings import MODEL_SIZE

model = None


def load_model():
    global model
    if model is None:
        print("Loading Whisper model...")
        model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
        print("Model loaded.")


def transcribe(audio):
    load_model()

    audio = np.concatenate(audio)

    if np.max(np.abs(audio)) > 0:
        audio = audio / np.max(np.abs(audio))

    segments, _ = model.transcribe(audio, beam_size=5)
    return " ".join([s.text for s in segments]).strip()