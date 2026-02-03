import pyautogui

class ScreenMapper:
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()

    # Chuyển từ tọa độ của mediapipe sang pixel
    def map_to_screen(self, x_norm, y_norm):
        # x_norm, y_norm: giá trị từ 0 → 1 do Mediapipe chuẩn hóa

        screen_x = int(x_norm * self.screen_width)
        screen_y = int(y_norm * self.screen_height)
        return screen_x, screen_y

    def get_screen(self):
        return [self.screen_width, self.screen_height]