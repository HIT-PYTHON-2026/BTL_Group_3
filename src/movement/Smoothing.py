import pyautogui

class Smoothing:
    def __init__(self, alpha = 0.2, screen_width = 1200, screen_height = 800):
        self.alpha = alpha
        self.prev_hand_x = None
        self.prev_hand_y = None
        self.prev_dx = 0.0
        self.prev_dy = 0.0
        self.gain = 4
        self.screen_w = screen_width
        self.screen_h = screen_height

    def smooth(self, hand_landmarks):
        #Lấy vị trí con trỏ chuột trên màn hình
        cursor_x, cursor_y = pyautogui.position()

        # Lấy tọa độ đầu ngón trỏ (landmark 8)
        index_tip = hand_landmarks[8]

        # Frame đầu tiên: chỉ lưu vị trí tay
        if self.prev_hand_x is None:
            self.prev_hand_x = index_tip.x
            self.prev_hand_y = index_tip.y
            return cursor_x, cursor_y
        else:
            # Delta tay (tọa độ chuẩn hóa)
            dx = index_tip.x - self.prev_hand_x
            dy = index_tip.y - self.prev_hand_y

            # EMA làm mượt delta
            dx = self.alpha * dx + (1 - self.alpha) * self.prev_dx
            dy = self.alpha * dy + (1 - self.alpha) * self.prev_dy
            self.prev_dx, self.prev_dy = dx, dy

            # Khuếch đại delta → tăng độ nhạy
            cursor_x += dx * self.screen_w * self.gain
            cursor_y += dy * self.screen_h * self.gain

            # Giữ chuột trong màn hình
            cursor_x = max(0, min(self.screen_w, cursor_x))
            cursor_y = max(0, min(self.screen_h, cursor_y))

            # Cập nhật tay cũ
            self.prev_hand_x = index_tip.x
            self.prev_hand_y = index_tip.y

        return int(cursor_x), int(cursor_y)
