from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # ← thêm dòng này

from backend.api.control import router as control_router
from backend.websocket.gesture_ws import router as ws_router
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",      # Live Server của bạn
        "http://localhost:5500",      # nếu dùng localhost
        "*"                           # tạm cho phép tất cả (chỉ dùng khi dev)
    ],
    allow_credentials=True,
    allow_methods=["*"],              # cho phép POST, GET, OPTIONS...
    allow_headers=["*"],              # cho phép Content-Type, Authorization...
)

BASE_DIR = os.getcwd()   # thư mục đang chạy uvicorn

# app.mount(
#     "/assets",
#     StaticFiles(directory=os.path.join(BASE_DIR, "frontend", "assets")),
#     name="assets"
# )

# Include router sau middleware
app.include_router(control_router)
app.include_router(ws_router)