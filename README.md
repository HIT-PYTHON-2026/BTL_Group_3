# ✋ Hand Gesture Mouse Control

> Điều khiển chuột máy tính bằng cử chỉ tay thông qua camera, sử dụng **MediaPipe Hand Landmarker** và **PyAutoGUI**.

![Screenshot](screenshot.png)

---

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Công nghệ sử dụng](#-công-nghệ-sử-dụng)
- [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
- [Cài đặt](#-cài-đặt)
- [Hướng dẫn cử chỉ](#-hướng-dẫn-cử-chỉ)
- [API Backend](#-api-backend)
- [Cấu hình](#-cấu-hình)

---

## 📖 Giới thiệu

Dự án cho phép người dùng **điều khiển con trỏ chuột hoàn toàn bằng tay** thông qua webcam hoặc camera ngoài (IP camera). Hệ thống nhận diện 21 điểm landmark trên bàn tay bằng mô hình **MediaPipe Hand Landmarker**, sau đó phân tích cử chỉ để thực hiện các thao tác chuột như di chuyển, click trái/phải, double click, kéo thả, cuộn trang và chụp ảnh màn hình.

Ứng dụng bao gồm:
- **Backend** (FastAPI + WebSocket): xử lý gesture, điều khiển chuột, stream video real-time.
- **Frontend** (HTML/CSS/JS): giao diện dashboard hiển thị camera, trạng thái hệ thống, bảng điều khiển và hướng dẫn cử chỉ.

---

## ✨ Tính năng

| Tính năng | Mô tả |
|---|---|
| 🖱️ **Di chuyển chuột** | Dùng đầu ngón trỏ tay phải để điều khiển con trỏ |
| 🖱️ **Click trái** | Ngón cái và ngón trỏ tay trái chạm nhau ở đầu ngón (landmark 4 ↔ 8) |
| 🖱️ **Click phải** | Ngón cái chạm vào gốc ngón trỏ tay trái (landmark 4 ↔ 5) |
| 🖱️ **Double click** | Thực hiện click trái 2 lần liên tiếp trong vòng 0.3 giây |
| ✊ **Kéo thả (Drag)** | Giữ cử chỉ click trái liên tục > 0.5 giây để kéo, buông tay để thả |
| 📜 **Cuộn trang (Scroll)** | Tay phải gập 4 ngón, chỉ duỗi ngón cái — di chuyển ngón cái lên/xuống để cuộn |
| 📸 **Chụp màn hình (Snap)** | Chỉ có tay trái trên màn hình, ngón cái và ngón út duỗi ra |
| 🎵 **Âm thanh click** | Phát âm thanh khi click (có thể bật/tắt) |
| ⚙️ **Cài đặt động** | Điều chỉnh độ nhạy, làm mượt, ngưỡng chạm qua giao diện web |
| 📡 **Stream video real-time** | WebSocket truyền frame camera + trạng thái tay lên frontend |

---

## 🛠️ Công nghệ sử dụng

| Thành phần | Công nghệ |
|---|---|
| Nhận diện bàn tay | [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) (Hand Landmarker Task API) |
| Xử lý ảnh | [OpenCV](https://opencv.org/) (`opencv-python`) |
| Điều khiển chuột | [PyAutoGUI](https://pyautogui.readthedocs.io/) |
| Backend API | [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) |
| Giao diện web | HTML5, CSS3, JavaScript (Vanilla) |
| Âm thanh | [Pygame](https://www.pygame.org/) (mixer) |
| Biến môi trường | [python-dotenv](https://pypi.org/project/python-dotenv/) |

---

## 📁 Cấu trúc thư mục

```
hand_gesture_mouse/
│
├── backend/                    # Backend API (FastAPI)
│   ├── app.py                  # Khởi tạo FastAPI app, CORS, mount router
│   ├── state.py                # Singleton GestureEngine dùng chung
│   │
│   ├── api/
│   │   └── control.py          # REST API: /api/start, /api/stop, /api/settings, /api/sound
│   │
│   ├── model/
│   │   └── schemas.py          # Pydantic schema: SettingsUpdate
│   │
│   └── websocket/
│       └── gesture_ws.py       # WebSocket /ws/gesture: stream frame + trạng thái
│
├── frontend/                   # Giao diện web dashboard
│   ├── index.html              # Trang chính: camera view, bảng điều khiển, hướng dẫn
│   ├── index.js                # Logic JS: WebSocket client, gọi API, cập nhật UI
│   ├── style.css               # Giao diện CSS
│   ├── assets/                 # Hình ảnh minh họa cử chỉ
│   └── sounds/                 # Âm thanh click
│
├── model/
│   └── hand_landmarker.task    # Model MediaPipe Hand Landmarker (pre-trained)
│
├── src/                        # Core xử lý gesture
│   ├── main.py                 # Entry point chạy standalone (không qua web)
│   ├── engine.py               # GestureEngine: vòng lặp chính, quản lý thread
│   │
│   ├── actions/                # Các hành động chuột
│   │   ├── Distance_calc.py    # Tính khoảng cách Euclidean 3D giữa 2 landmark
│   │   ├── DoubleClick.py      # Phát hiện double click (2 click trong ≤ 0.3s)
│   │   ├── Drag.py             # Phát hiện kéo thả (giữ click > 0.5s)
│   │   ├── Finger_count.py     # Đếm số ngón tay đang mở (mỗi tay)
│   │   ├── Move.py             # Lấy tọa độ di chuyển con trỏ từ ngón trỏ tay phải
│   │   ├── Scroll.py           # Xử lý cuộn trang theo vị trí ngón cái
│   │   ├── Show.py             # Overlay: vẽ FPS, số ngón tay, vùng scroll lên frame
│   │   ├── SingleClick.py      # Phát hiện click trái/phải dựa trên khoảng cách ngón
│   │   └── Snap.py             # Chụp ảnh màn hình khi ngón cái + ngón út duỗi
│   │
│   ├── capture/                # Thu nhận video
│   │   ├── Camera.py           # Mở webcam/IP camera (640×480), lật gương
│   │   └── Hand_initializer.py # Khởi tạo MediaPipe HandLandmarker, detect & vẽ landmark
│   │
│   ├── movement/               # Xử lý di chuyển con trỏ
│   │   ├── ScreenMapper.py     # Chuyển tọa độ chuẩn hóa (0-1) → pixel màn hình
│   │   └── Smoothing.py        # Làm mượt con trỏ bằng EMA + gain (độ nhạy)
│   │
│   ├── state/                  # Quản lý trạng thái
│   │   └── State.py            # Xác định mode: click / drag / scroll / sleep
│   │
│   └── config/
│       └── Constant.py         # Hằng số: ngưỡng click, scroll, smoothing, FPS...
│
├── .env                        # Biến môi trường (URL_SCREEN cho IP camera)
├── requirements.txt            # Danh sách thư viện Python
├── screenshot.png              # Ảnh chụp giao diện
├── .gitignore
└── README.md
```

---

## ⚡ Cài đặt

### Yêu cầu hệ thống

- **Python** 3.9+
- **Webcam** hoặc IP camera (ví dụ: DroidCam)
- Hệ điều hành: Windows / macOS / Linux

### Các bước cài đặt

1. **Clone repository:**
   ```bash
   git clone <repo-url>
   cd BTL_Python_Private
   ```

2. **Tạo môi trường ảo:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Cài đặt thư viện:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Cấu hình camera** (tuỳ chọn):

   Nếu dùng IP camera, tạo/sửa file `.env`:
   ```
   URL_SCREEN="http://<ip-camera>:<port>/video"
   ```
   Nếu dùng webcam mặc định, không cần cấu hình (hệ thống tự dùng camera index `0`).

---

## 🤚 Hướng dẫn cử chỉ

### Quy tắc chung

| Tay | Vai trò |
|---|---|
| **Tay phải** | Di chuyển con trỏ chuột (đầu ngón trỏ) |
| **Tay trái** | Thực hiện hành động click |

> ⚠️ Camera bị lật gương, nên tay trái thực tế sẽ hiển thị bên phải trên màn hình.

### Các chế độ (Mode)

Hệ thống tự động xác định chế độ dựa trên số tay và cử chỉ:

| Chế độ | Điều kiện | Hành động |
|---|---|---|
| **Click** | Có tay trái xuất hiện trên camera | Di chuyển chuột + thực hiện click |
| **Drag** | Giữ cử chỉ click trái liên tục > 0.5s | Kéo thả đối tượng |
| **Scroll** | Chỉ có tay phải, gập 4 ngón, duỗi ngón cái | Cuộn lên/xuống theo vị trí ngón cái |
| **Sleep** | Không thuộc chế độ nào ở trên | Nghỉ, không thao tác |

### Hành động chuột (trong chế độ Click)

| Hành động | Cử chỉ tay trái | Minh họa |
|---|---|---|
| **Click trái** | Ngón cái chạm đầu ngón trỏ (landmark 4 ↔ 8) | ![Click trái](frontend/assets/img/Left%20Click.png) |
| **Click phải** | Ngón cái chạm gốc ngón trỏ (landmark 4 ↔ 5) | ![Click phải](frontend/assets/img/Right%20Click.png) |
| **Double click** | Click trái 2 lần trong ≤ 0.3 giây | — |
| **Chụp màn hình** | Chỉ tay trái, ngón cái + ngón út duỗi ra (không có tay phải) | ![Snap](frontend/assets/img/Snap.png) |

### Các chế độ tay — Minh họa

| Chế độ | Minh họa | Mô tả |
|---|---|---|
| **Cuộn (Scroll)** | ![Scroll](frontend/assets/img/Scroll.png) | Tay phải gập 4 ngón, ngón cái duỗi ra |
| **Kéo thả (Drag)** | ![Drag](frontend/assets/img/Drag.png) | Giữ cử chỉ click trái liên tục > 0.5s |
| **Nghỉ (Sleep)** | ![Drop](frontend/assets/img/Drop.png) | Không thuộc chế độ nào |

### Cuộn trang (Scroll)

- Ngón cái **ở 1/3 trên** màn hình → cuộn **lên**
- Ngón cái **ở 1/3 dưới** màn hình → cuộn **xuống**
- Ngón cái **ở 1/3 giữa** → vùng an toàn, không cuộn
- Tốc độ cuộn tỉ lệ thuận với khoảng cách ngón cái đến vùng giữa

---

## 🌐 API Backend

Backend chạy trên FastAPI, cung cấp các endpoint sau:

### REST API

| Method | Endpoint | Mô tả |
|---|---|---|
| `POST` | `/api/start` | Bắt đầu nhận diện gesture |
| `POST` | `/api/stop` | Dừng nhận diện |
| `POST` | `/api/settings` | Cập nhật cài đặt (body JSON) |
| `POST` | `/api/sound?enabled=true` | Bật/tắt âm thanh click |

### Body `/api/settings`

```json
{
  "sensitivity": 4.0,
  "smoothing": 0.2,
  "touch_threshold": 0.2,
  "click_threshold": 0.35,
  "double_click_threshold": 0.15,
  "cursor_scale": 1.0
}
```

| Tham số | Khoảng | Mặc định | Mô tả |
|---|---|---|---|
| `sensitivity` | 0 – 9 | 4.0 | Độ nhạy di chuyển con trỏ (gain) |
| `smoothing` | 0 – 0.7 | 0.2 | Hệ số làm mượt EMA (alpha) |
| `touch_threshold` | 0 – 1 | 0.2 | Ngưỡng khoảng cách để xác định chạm |
| `click_threshold` | 0 – 1 | 0.35 | Ngưỡng click |
| `double_click_threshold` | 0 – 0.5 | 0.15 | Thời gian tối đa giữa 2 click |
| `cursor_scale` | 0.5 – 2 | 1.0 | Độ lớn con chuột |

### WebSocket

| Endpoint | Mô tả |
|---|---|
| `ws://127.0.0.1:8000/ws/gesture` | Stream JSON chứa frame (base64 JPEG), trạng thái tay, mode |

**Dữ liệu WebSocket gửi về:**

```json
{
  "frame": "<base64 JPEG>",
  "hand_state": "right | left | both | none",
  "system_state": "active | inactive",
  "mode": "click | drag | scroll | sleep"
}
```

---

## ⚙️ Cấu hình

Các hằng số cấu hình nằm trong `src/config/Constant.py`:

| Hằng số | Giá trị | Mô tả |
|---|---|---|
| `THRESHOLD_LEFT_CLICK` | 0.05 | Ngưỡng khoảng cách click trái |
| `THRESHOLD_RIGHT_CLICK` | 0.03 | Ngưỡng khoảng cách click phải |
| `THRESHOLD_DOUBLE_CLICK` | 0.3s | Thời gian tối đa giữa 2 click |
| `DRAG_TIME` | 0.5s | Thời gian giữ click để vào chế độ kéo |
| `MAX_SCROLL` | 300 | Tốc độ cuộn tối đa |
| `MIN_SCROLL` | 30 | Tốc độ cuộn tối thiểu |
| `THRESHOLD_SMOOTH` | 0.2 | Hệ số EMA làm mượt |
| `GAIN` | 4 | Độ nhạy (hệ số khuếch đại) |
| `min_hand_detection_confidence` | 0.7 | Ngưỡng phát hiện bàn tay |
| `min_hand_presence_confidence` | 0.5 | Ngưỡng xác nhận có tay |
| `min_tracking_confidence` | 0.7 | Ngưỡng theo dõi tay |

---

## 👥 Nhóm phát triển

**Nhóm 3** — Bài tập lớn Python, HIT

---
