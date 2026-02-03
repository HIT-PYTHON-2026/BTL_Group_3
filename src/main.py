import cv2
import mediapipe as mp
import pyautogui
import time
import os
from dotenv import load_dotenv
from datetime import datetime
from src.actions.DoubleClick import DoubleClick
from src.actions import SingleClick
from src.actions import Drag
from src.capture import Camera, Hand_initializer
from src.movement import Smoothing, ScreenMapper

from src.actions.Scroll import Scroll
from src.capture.Hand_initializer import HandInitializer

# Khởi tạo object DoubleClick
doubleClick = DoubleClick()

# Khởi tạo object Drag
drag = Drag()

# Khởi tạo object Scoll
scroll = Scroll()

#Khởi tạo biến click để tránh spam click
last_frame_left_click = False
last_frame_right_click = False

# Tắt failsafe pyautogui (cẩn thận, chỉ dùng trong test)
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.01  # Giảm độ trễ nhỏ

# Biến state mode
mode = "move"

landmarker = HandInitializer()

# Danh sách kết nối landmarks tay (21 điểm) - chuẩn từ MediaPipe
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),       # Ngón cái
    (0, 5), (5, 6), (6, 7), (7, 8),       # Ngón trỏ
    (5, 9), (9, 13), (13, 17), (0, 17),   # Lòng bàn tay
    (9, 10), (10, 11), (11, 12),          # Ngón giữa
    (13, 14), (14, 15), (15, 16),         # Ngón áp út
    (17, 18), (18, 19), (19, 20)          # Ngón út
]

def draw_hand_landmarks(frame, hand_landmarks):
    """Vẽ 21 landmarks + đường nối thủ công bằng OpenCV (không dùng drawing_utils)"""
    if not hand_landmarks:
        return

    h, w, _ = frame.shape

    # Vẽ các điểm (xanh lá)
    for lm in hand_landmarks:
        cx, cy = int(lm.x * w), int(lm.y * h)
        cv2.circle(frame, (cx, cy), 5, (0, 255, 0), cv2.FILLED)

    # Vẽ đường nối (đỏ)
    for conn in HAND_CONNECTIONS:
        start_idx, end_idx = conn
        if start_idx < len(hand_landmarks) and end_idx < len(hand_landmarks):
            start_lm = hand_landmarks[start_idx]
            end_lm = hand_landmarks[end_idx]
            x1, y1 = int(start_lm.x * w), int(start_lm.y * h)
            x2, y2 = int(end_lm.x * w), int(end_lm.y * h)
            cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)

def count_fingers(landmarks):
    """Đếm số ngón tay giơ lên (logic tương tự code cũ)"""
    if not landmarks:
        return 0

    return SingleClick.count_fingers(landmarks)


def main():
    global last_frame_left_click, last_frame_right_click
    global mode

    load_dotenv()
    camera = Camera(os.getenv("URL_SCREEN"))

    print("=" * 60)
    print("HAND TRACKING MOUSE CONTROL")
    print("Nhấn 'q' để thoát")
    print("=" * 60)

    if not camera.isOpened():
        print("Lỗi: Không mở được camera.")
        return

    screenMapper = ScreenMapper()
    prev_frame_time = time.time()

    while True:
        frame = camera.read_frame()
        if not frame is None:
            break
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        result = landmarker.detect(frame)

        finger_count_left = 0
        finger_count_right = 0

        if result.hand_landmarks:
            # Đếm ngón tay
            for i, hand_landmarks in enumerate(result.hand_landmarks):
                draw_hand_landmarks(frame, hand_landmarks)

                hand_label = result.handedness[i][0].category_name
                # Bị ngược do lật ngang gương
                if hand_label == "Left":
                    finger_count_right = count_fingers(hand_landmarks)
                elif hand_label == "Right":
                    finger_count_left = count_fingers(hand_landmarks)

            if (mode != "drag"):
                if (finger_count_left == 1) and (finger_count_right == 1):
                    mode = "scroll"
                else:
                    mode = "move"

            # Move or Drag mode
            if (mode != "scroll"):
                # Logic move của chuột
                for i, hand_landmarks in enumerate(result.hand_landmarks):
                    hand_label = result.handedness[i][0].category_name
                    #Tay phải điều khiển chuột (bị ngược do đang lật ngang gương)
                    if hand_label == "Left" :
                        if (finger_count_right < 5): continue

                        # Làm mượt
                        w, h = screenMapper.get_screen()
                        smoothing = Smoothing(0.2, w, h)

                        # Tọa độ chuột cần đi đến
                        cursor_x, cursor_y = smoothing.smooth(hand_landmarks)

                        # Di chuyển chuột
                        pyautogui.moveTo(cursor_x, cursor_y)

                    # Logic click ở tay trái (ngược do đang lật ngang)
                    elif hand_label == "Right":
                        # Move mode
                        if mode == "move":
                            # Cần kiểm tra xem frame trước có phải right click không, phải chuyển trạng thái từ False -> True 2 lần thì mới tính là double click
                            if (SingleClick.left_click(hand_landmarks)):
                                # Drag mode: on
                                if (drag.update(True, datetime.now())):
                                    mode = "drag"
                                    pyautogui.mouseDown()

                                # Left Click
                                elif (last_frame_left_click == False):
                                    last_frame_left_click = True
                                    print("Left Click")
                                    pyautogui.click(button = "left")
                                    # print (Euclidean.calculate_distance(hand_landmarks[4], hand_landmarks[8]))
                                    if (doubleClick.update(True, datetime.now())):
                                        print("Double Click")
                                        pyautogui.doubleClick()
                            else:
                                last_frame_left_click = False

                            # Logic right click
                            if (SingleClick.right_click(hand_landmarks)):
                                if (last_frame_right_click == False):
                                    last_frame_right_click = True
                                    print("Right Click")
                                    pyautogui.click(button = "right")
                            else:
                                last_frame_right_click = False

                        # Drag mode: off
                        else:
                            # Không left click nữa thì off
                            if not (SingleClick.left_click(hand_landmarks)):
                                pyautogui.mouseUp()
                                mode = "move"

            # Scroll mode
            else:
                h, w, _ = frame.shape

                line1_y = int((3 / 10) * h)
                line2_y = int((7 / 10) * h)

                # Vẽ 2 đường ngang màu vàng
                cv2.line(frame, (0, line1_y), (w, line1_y), (0, 255, 255), 2)
                cv2.line(frame, (0, line2_y), (w, line2_y), (0, 255, 255), 2)

                y_hand = 0
                for i, hand_landmarks in enumerate(result.hand_landmarks):
                    hand_label = result.handedness[i][0].category_name
                    # Tay phải điều khiển chuột (bị ngược do đang lật ngang gương)
                    if hand_label == "Left":
                        #Đầu ngón cái
                        y_hand = hand_landmarks[4].y

                print (scroll.scroll(y_hand))



        print (mode)

        # Hiển thị số ngón + FPS
        cv2.putText(frame, f"Fingers_right: {finger_count_right}", (10, 70),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
        cv2.putText(frame, f"Fingers_left: {finger_count_left}", (10, 120),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

        curr_time = time.time()
        fps = 1 / (curr_time - prev_frame_time) if curr_time > prev_frame_time else 0
        prev_frame_time = curr_time
        cv2.putText(frame, f"FPS: {int(fps)}", (10, 30),
                    cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

        cv2.imshow("Hand Mouse Control", frame)

    # Giải phóng
    camera.release()
    landmarker.close()
    print("Chương trình đã dừng. Tài nguyên đã giải phóng.")


if __name__ == "__main__":
    main()