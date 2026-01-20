# Voice Intent API (FastAPI)

ระบบรับไฟล์เสียง (.wav) → แปลงเสียงเป็นข้อความ (STT) → วิเคราะห์ Intent

## Project Structure
.
├── main.py                # FastAPI entry point
├── stt.py                 # Speech-to-Text logic
├── intent.py              # Intent classification
├── typhoon_service.py     # Typhoon LLM service
├── venv/                  # Python virtual environment

## Requirements
- Python 3.10+
- pip

## Create Virtual Environment
```powershell
python -m venv venv
venv\Scripts\activate
หรือ
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
```

## Install Dependencies
```powershell
python -m pip install fastapi uvicorn python-multipart
python -m pip install faster-whisper torch
หรือ
pip install -r requirements.txt
```

## Run the Application (Windows)

### 1. Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

## Login Hugging Face
### register/login Hugging Face
https://huggingface.co/
### create token
https://huggingface.co/settings/tokens
### Login ในเครื่อง
```powershell
pip install --upgrade huggingface_hub
hf auth login
```

### Run the Application
```powershell
uvicorn main:app --reload
uvicorn main:app --port 8000    # Run on port 8000
```