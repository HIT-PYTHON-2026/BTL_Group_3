import pyautogui
from src.constant.Constant import Constant

class Smoothing:
    def __init__(self, alpha=None, screen_width=None, screen_height=None):
        self.alpha = Constant.THRESHOLD_SMOOTH if alpha is None else alpha
        self.screen_width = Constant.SCREEN_WIDTH if screen_width is None else screen_width
        self.screen_height = Constant.SCREEN_HEIGHT if screen_height is None else screen_height

        self.prev_hand_x = None
        self.prev_hand_y = None
        self.prev_dx = 0.0
        self.prev_dy = 0.0
        self.gain = Constant.GAIN

    def smooth(self, hand_landmarks):
        #Lấy vị trí con trỏ chuột trên màn hình
        cursor_x, cursor_y = pyautogui.position()

        # Lấy tọa độ đầu ngón trỏ (landmark 8)
        index_tip = hand_landmarks[8]

        # Frame đầu tiên: chỉ lưu vị trí tay
        if self.prev_hand_x is None:
            self.prev_hand_x = index_tip.x
            self.prev_hand_y = index_tip.y
        else:
            # Delta tay (tọa độ chuẩn hóa)
            dx = index_tip.x - self.prev_hand_x
            dy = index_tip.y - self.prev_hand_y

            # EMA làm mượt delta
            dx = self.alpha * dx + (1 - self.alpha) * self.prev_dx
            dy = self.alpha * dy + (1 - self.alpha) * self.prev_dy
            self.prev_dx, self.prev_dy = dx, dy

            # Khuếch đại delta → tăng độ nhạy
            cursor_x += dx * self.screen_width * self.gain
            cursor_y += dy * self.screen_height * self.gain

            # Giữ chuột trong màn hình
            cursor_x = max(0, min(self.screen_width, cursor_x))
            cursor_y = max(0, min(self.screen_height, cursor_y))

            # Cập nhật tay cũ
            self.prev_hand_x = index_tip.x
            self.prev_hand_y = index_tip.y

        return int(cursor_x), int(cursor_y)
