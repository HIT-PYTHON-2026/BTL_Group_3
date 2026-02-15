import time
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import cv2
from src.config.Constant import Constant
import os

class HandInitializer:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.normpath(
            os.path.join(BASE_DIR, "..", "..", "model", "hand_landmarker.task")
        )

        BaseOptions = python.BaseOptions
        HandLandmarker = vision.HandLandmarker
        HandLandmarkerOptions = vision.HandLandmarkerOptions
        VisionRunningMode = vision.RunningMode

        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=2,
            min_hand_detection_confidence=Constant.min_hand_detection_confidence,
            min_hand_presence_confidence=Constant.min_hand_presence_confidence,
            min_tracking_confidence=Constant.min_tracking_confidence,
        )

        self.landmarker = HandLandmarker.create_from_options(options)

    def detect(self, frame):
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        timestamp_ms = int(time.time() * 1000)

        result = self.landmarker.detect_for_video(mp_image, timestamp_ms)

        return result

    def draw_hand_landmarks(self, result, frame):
        HAND_CONNECTIONS = Constant.HAND_CONNECTIONS
        if result.hand_landmarks:
        # result.hand_landmarks là ds các bàn tay
        # mỗi bàn tay gồm 21 landmarrk
        # mỗi landmark có tọa độ (x,y,z)
        
            # Đếm ngón tay
            for i, hand_landmarks in enumerate(result.hand_landmarks):
                if not hand_landmarks:
                    return

                h, w, _ = frame.shape


                # Vẽ đường nối (đỏ)
                for conn in HAND_CONNECTIONS:
                    start_idx, end_idx = conn
                    if start_idx < len(hand_landmarks) and end_idx < len(hand_landmarks):
                        start_lm = hand_landmarks[start_idx]
                        end_lm = hand_landmarks[end_idx]
                        x1, y1 = int(start_lm.x * w), int(start_lm.y * h)
                        x2, y2 = int(end_lm.x * w), int(end_lm.y * h)
                        cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)

            # Vẽ các điểm (xanh lá)
                for lm in hand_landmarks:
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    cv2.circle(frame, (cx, cy), 3, (0, 255, 0), cv2.FILLED)

    def close(self):
        self.landmarker.close()
