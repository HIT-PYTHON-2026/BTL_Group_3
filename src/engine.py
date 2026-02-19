import threading
import os
import pyautogui

from dotenv import load_dotenv
from src.actions.DoubleClick import DoubleClick
from src.actions.Drag import Drag
from src.capture.Camera import Camera
from src.movement.Smoothing import Smoothing
from src.movement.ScreenMapper import ScreenMapper
from src.actions.Scroll import Scroll
from src.capture.Hand_initializer import HandInitializer
from src.actions.Show import Show
from src.actions.SingleClick import SingleClick
from src.state.State import State
from src.actions.Move import Move
from src.config.Constant import Constant


class GestureEngine:
    def __init__(self):
        load_dotenv()

        # Khởi tạo các object
        self.doubleClick = DoubleClick()
        self.drag = Drag()
        self.scroll = Scroll()
        self.screenMapper = ScreenMapper()
        w, h = self.screenMapper.get_screen()
        self.smoothing = Smoothing(Constant.THRESHOLD_SMOOTH, w, h)
        self.move = Move(self.smoothing)
        self.singleClick = SingleClick()
        self.state = State()
        self.show = Show()
        self.landmarker = HandInitializer()

        self.camera = None
        self.running = False
        self.thread = None
        self.current_frame = None
        self.mode = None

        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0.01

        self.current_status = {
            "right_hand": "",
            "left_hand": ""
        }


    def start(self):
        if self.running:
            return

        # Reset trạng thái lần start mới
        self.current_frame = None
        self.mode = None

        # Khởi tạo lại các object cần thiết để landmark & action hoạt động
        self.state = State()
        self.show = Show()
        self.landmarker = HandInitializer()

        # Khởi tạo camera mới
        self.camera = Camera(0)

        # cờ chạy
        self.running = True
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()


        print("=== THREAD COUNT ===")
        print("Active thread count:", threading.active_count())

        print("=== THREAD LIST ===")
        for t in threading.enumerate():
            print("Thread name:", t.name)


    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join()  # Đợi cho thread đó chạy xong rồi mới đi tiếp

        # Cleanup camera & các object liên quan
        if self.camera:
            self.camera.release()
            self.camera = None

        if self.landmarker:
            self.landmarker.close()
            self.landmarker = None

        self.show = None
        self.state = None
        self.thread = None
        self.current_frame = None
        self.mode = None

    def _loop(self):
        while self.running:
            frame = self.camera.read_frame()
            if frame is None:
                continue

            # Cập nhật frame hiển thị
            self.show.set_frame(frame)

            # Detect hand & vẽ landmark
            result = self.landmarker.detect(frame)
            self.landmarker.draw_hand_landmarks(result, frame)

            self.current_status["right_hand"] = ""
            self.current_status["left_hand"] = ""

            right_hand_detected = False
            left_hand_detected = False

            if result and result.handedness:
                for i, handedness in enumerate(result.handedness):
                    label = handedness[0].category_name  # "Left" hoặc "Right"

                    # Do camera lật gương
                    if label == "Left":
                        right_hand_detected = True
                    elif label == "Right":
                        left_hand_detected = True



            # Xử lý gesture & điều khiển chuột
            last_mode = self.mode
            self.mode = self.state.get_mode(result)



            if self.mode != "drag" and last_mode == "drag":
                pyautogui.mouseUp()

            if self.mode == "click" and left_hand_detected:
                if self.singleClick.right_click(result):
                    pyautogui.click(button="right")
                    self.current_status["left_hand"] = "Right Click"

                elif self.singleClick.left_click(result):
                    if self.doubleClick.update(True):
                        pyautogui.doubleClick()
                        self.current_status["left_hand"] = "Double Click"
                    else:
                        pyautogui.click(button="left")
                        self.current_status["left_hand"] = "Left Click"

                if right_hand_detected:
                    cursor = self.move.get_move_to(result)
                    if cursor:
                        pyautogui.moveTo(cursor[0], cursor[1])
                        self.current_status["right_hand"] = "Move"

            elif self.mode == "drag" and left_hand_detected:
                if last_mode != "drag":
                    pyautogui.mouseDown()
                else:
                    cursor = self.move.get_move_to(result)
                    if cursor:
                        pyautogui.moveTo(cursor[0], cursor[1])
            elif self.mode == "scroll" and left_hand_detected:
                value = self.scroll.scroll(result)
                pyautogui.scroll(value)
                self.current_status["left_hand"] = "Scroll"
            else:
                pass

            # Vẽ overlay trên frame
            self.show.draw_finger_count(result)
            self.show.draw_fps()

            # Lưu frame hiện tại để gửi WebSocket
            self.current_frame = self.show.get_frame()

        # Cleanup khi dừng
        self._cleanup()

    def get_frame(self):
        return self.current_frame
    
    def get_status(self):
        return self.current_status


    def _cleanup(self):
        if self.camera:
            self.camera.release()
            self.camera = None
        if self.landmarker:
            self.landmarker.close()
            self.landmarker = None