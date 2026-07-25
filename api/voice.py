import os
import shutil

from fastapi import APIRouter, UploadFile, File

from voice.assistant import VoiceAssistant


router = APIRouter(
    prefix="/voice",
    tags=["Voice Assistant"]
)

assistant = VoiceAssistant()


@router.post("/chat")
async def voice_chat(audio: UploadFile = File(...)):

    save_path = f"data/recordings/{audio.filename}"

    os.makedirs("data/recordings", exist_ok=True)

    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    result = await assistant.converse(save_path)

    return result