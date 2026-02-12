from fastapi import FastAPI
from backend.api.control import router as control_router
from backend.websocket.gesture_ws import router as ws_router

app = FastAPI()

app.include_router(control_router)
app.include_router(ws_router)
