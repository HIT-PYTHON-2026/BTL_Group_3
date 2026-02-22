import pyautogui
from src.config.Constant import Constant

class Smoothing:
    def __init__(self, alpha=0.2, screen_width=1200, screen_height=800, gain=4.0):
        self.alpha = alpha              # smoothing factor (từ settings: Làm mượt)
        self.gain = gain                # độ nhạy (từ settings: Độ nhạy)
        self.screen_w = screen_width
        self.screen_h = screen_height

        self.prev_hand_x = None
        self.prev_hand_y = None
        self.prev_dx = 0.0
        self.prev_dy = 0.0

    def smooth(self, hand_landmarks):
        # Lấy vị trí con trỏ chuột hiện tại
        cursor_x, cursor_y = pyautogui.position()

        # Lấy tọa độ đầu ngón trỏ (landmark 8)
        index_tip = hand_landmarks[8]

        if self.prev_hand_x is None:
            # Frame đầu tiên: khởi tạo vị trí tay
            self.prev_hand_x = index_tip.x
            self.prev_hand_y = index_tip.y
            return int(cursor_x), int(cursor_y)

        # Tính delta tay (tọa độ chuẩn hóa 0-1)
        dx = index_tip.x - self.prev_hand_x
        dy = index_tip.y - self.prev_hand_y

        # EMA làm mượt delta
        dx = self.alpha * dx + (1 - self.alpha) * self.prev_dx
        dy = self.alpha * dy + (1 - self.alpha) * self.prev_dy
        self.prev_dx, self.prev_dy = dx, dy

        # Khuếch đại delta bằng gain (độ nhạy) và chuyển sang pixel màn hình
        cursor_x += dx * self.screen_w * self.gain
        cursor_y += dy * self.screen_h * self.gain

        # Giới hạn trong màn hình
        cursor_x = max(0, min(self.screen_w, cursor_x))
        cursor_y = max(0, min(self.screen_h, cursor_y))

        # Cập nhật vị trí tay cũ
        self.prev_hand_x = index_tip.x
        self.prev_hand_y = index_tip.y

        return int(cursor_x), int(cursor_y)

    # Phương thức để cập nhật động từ settings
    def update_params(self, alpha=None, gain=None):
        if alpha is not None:
            self.alpha = max(0.0, min(1.0, alpha))     # giới hạn hợp lý
        if gain is not None:
            self.gain = max(0.0, gain)