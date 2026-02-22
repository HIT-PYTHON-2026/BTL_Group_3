from fastapi import APIRouter, WebSocket
from backend.state import engine
import base64
import cv2
import asyncio
import json

router = APIRouter()

@router.websocket("/ws/gesture")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    while True:
        frame = engine.get_frame()

        if frame is not None:
            _, buffer = cv2.imencode(".jpg", frame)
            jpg = base64.b64encode(buffer).decode("utf-8")

            # Lấy trạng thái từ engine
            hand_state = engine.get_hand_state()      # right / left / both / none
            system_state = "active" if engine.running else "inactive"

            mode = engine.get_mode_hand()
            # print ("type", type(mode))

            await websocket.send_text(json.dumps({
                "frame": jpg,
                "hand_state": hand_state,
                "system_state": system_state,
                "mode": mode
            }))

        await asyncio.sleep(0.03)
