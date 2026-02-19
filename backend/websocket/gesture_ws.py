from fastapi import APIRouter, WebSocket
from backend.state import engine
import base64
import cv2
import asyncio

router = APIRouter()

@router.websocket("/ws/gesture")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    while True:
        frame = engine.get_frame()
        status = engine.get_status()

        if frame is not None:
            _, buffer = cv2.imencode(".jpg", frame)
            jpg = base64.b64encode(buffer).decode("utf-8")
            await websocket.send_json({
                "frame": jpg,
                "right_hand": status["right_hand"],
                "left_hand": status["left_hand"]
            })


        await asyncio.sleep(0.03)
