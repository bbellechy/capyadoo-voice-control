# stt.py
from faster_whisper import WhisperModel

model = WhisperModel(
    "large-v3",
    device="cpu",        #"cuda"
    compute_type="int8"
)
def speech_to_text(audio_path: str) -> str:
    segments, info = model.transcribe(audio_path, language="th")
    return " ".join([s.text.strip() for s in segments])
