# main.py
from fastapi import FastAPI, UploadFile, File
import tempfile, shutil
from stt import speech_to_text
from intent import classify_intent

app = FastAPI()

@app.post("/ai/voice-intent")
async def voice_intent(file: UploadFile = File(...)):
    # เซฟไฟล์เสียงลงเครื่องชั่วคราว
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        shutil.copyfileobj(file.file, tmp)
        audio_path = tmp.name

    # แปลงเสียง → ข้อความ (STT)
    text = speech_to_text(audio_path)
    # วิเคราะห์ intent ด้วย AI
    intent_res = classify_intent(text)

    return {
        "text": text,
        "intent": intent_res["intent"],
        "confidence": intent_res["confidence"]
    }
