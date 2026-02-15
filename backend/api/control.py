from fastapi import APIRouter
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
