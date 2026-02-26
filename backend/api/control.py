from fastapi import APIRouter, Body
from backend.model.schemas import SettingsUpdate
from backend.state import engine

router = APIRouter(prefix="/api")

@router.post("/start")  #/api/start
def start():
    engine.start()
    return {"status": "started"}

@router.post("/stop")
def stop():
    engine.stop()
    return {"status": "stopped"}

@router.post("/settings")
def update_settings(settings: SettingsUpdate = Body(...)):
    engine.update_settings(settings)

    return {"status": "settings updated", "new_values": settings.dict()}

@router.post("/sound")
def toggle_sound(enabled: bool):
    engine.set_sound(enabled)
    return {"sound_enabled": engine.sound_enabled}