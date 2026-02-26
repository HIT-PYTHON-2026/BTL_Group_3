import threading
import os
import pyautogui
import pygame

from dotenv import load_dotenv
from src.actions.DoubleClick import DoubleClick
from src.actions.Drag import Drag
from src.actions.Snap import Snap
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

        # Các giá trị mặc định (có thể bị override bởi /settings)
        self.sensitivity = 4.0
        self.smoothing_factor = 0.2
        self.touch_threshold = 0.05
        self.click_threshold = 0.35
        self.double_click_threshold = 0.15
        self.cursor_scale = 1.0

        # Khởi tạo các object (sẽ truyền tham số động vào)
        self.doubleClick = DoubleClick()
        self.singleClick = SingleClick()
        self.drag = Drag()
        self.scroll = Scroll()
        self.screenMapper = ScreenMapper()
        w, h = self.screenMapper.get_screen()
        self.smoothing = Smoothing(self.smoothing_factor, w, h)
        self.move = Move(self.smoothing)
        self.state = State()
        self.show = Show()
        self.landmarker = HandInitializer()
        self.snap = Snap()

        self.camera = None
        self.running = False
        self.thread = None
        self.current_frame = None
        self.mode = "sleep"
        self.hand_state = "none"

        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0.01

        pygame.mixer.init()
        self.click_sound = pygame.mixer.Sound("frontend/sounds/click.mp3")
        self.sound_enabled = True

    def start(self):
        if self.running:
            return

        # Reset trạng thái lần start mới
        self.current_frame = None
        self.mode = "sleep"

        # Khởi tạo lại các object cần thiết để landmark & action hoạt động
        self.state = State()
        self.show = Show()
        self.landmarker = HandInitializer()
        self.singleClick = SingleClick(touch_threshold=self.touch_threshold)
        self.doubleClick = DoubleClick(threshold=self.double_click_threshold)

        # Khởi tạo camera mới
        self.camera = Camera(os.getenv("URL_SCREEN", 0))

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

            # Lấy trạng thái số tay đã nhận diện
            if not result or not result.hand_landmarks:
                self.hand_state = "none"
            elif len(result.hand_landmarks) == 2:
                self.hand_state = "both"
            else:
                # chỉ 1 tay
                label = result.handedness[0][0].category_name
                # Do lật camera nên đảo lại
                if label == "Left":
                    self.hand_state = "right"
                else:
                    self.hand_state = "left"

            # Xử lý gesture & điều khiển chuột
            last_mode = self.mode
            self.mode = self.state.get_mode(result)

            if self.mode != "drag" and last_mode == "drag":
                pyautogui.mouseUp()

            if self.mode == "click":

                # Snap

                if self.snap.is_snap(result):
                    img = pyautogui.screenshot()
                    img.save("screenshot.png")
                #Click
                elif self.singleClick.right_click(result):
                    pyautogui.click(button="right")
                    if self.sound_enabled:
                        self.click_sound.play()
                    # print ("Right")
                elif self.singleClick.left_click(result):
                    if self.doubleClick.update(True):
                        pyautogui.doubleClick()
                        if self.sound_enabled:
                            self.click_sound.play()
                        # print ("Double")
                    else:
                        pyautogui.click(button="left")
                        if self.sound_enabled:
                            self.click_sound.play()
                        # print ("Left")

                cursor = self.move.get_move_to(result)
                if cursor:
                    pyautogui.moveTo(cursor[0], cursor[1])

            elif self.mode == "drag":
                if last_mode != "drag":
                    pyautogui.mouseDown()
                else:
                    cursor = self.move.get_move_to(result)
                    if cursor:
                        pyautogui.moveTo(cursor[0], cursor[1])
            elif self.mode == "scroll":
                value = self.scroll.scroll(result)
                pyautogui.scroll(value)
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

    def _cleanup(self):
        if self.camera:
            self.camera.release()
            self.camera = None
        if self.landmarker:
            self.landmarker.close()
            self.landmarker = None

    def update_settings(self, settings):
        self.sensitivity = settings.sensitivity
        self.smoothing_factor = settings.smoothing
        # self.touch_threshold = settings.touch_threshold

        # Áp dụng ngay vào các object con
        self.smoothing.update_params(alpha=self.smoothing_factor, gain=self.sensitivity)
        # self.singleClick.update_params(touch_threshold=self.touch_threshold)

    # Dùng trong hiển thị số tay đã có trong màn hình
    def get_hand_state(self):
        # print (self.hand_state)
        return self.hand_state

    # Dùng trong lấy mode của tay hiện tại
    def get_mode_hand(self):
        return self.mode
    
    # Dùng trong bật/tắt âm thanh
    def set_sound(self, enabled: bool):
        self.sound_enabled = enabled