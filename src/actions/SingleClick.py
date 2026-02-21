from src.actions import Distance_calc
from src.config.Constant import Constant

class SingleClick:
    def __init__(self, touch_threshold=Constant.THRESHOLD_LEFT_CLICK):
        """
        touch_threshold: khoảng cách ngón cái - ngón trỏ để coi là chạm (Ngưỡng chạm)
        click_debounce_distance: khoảng cách để reset trạng thái click (tránh spam)
        """
        self.touch_threshold = touch_threshold
        self.touch_threshold_right = Constant.THRESHOLD_RIGHT_CLICK
        # self.click_debounce_distance = click_debounce_distance

        self.last_frame_left_click = False
        self.last_frame_right_click = False

    def right_click(self, result):
        if not result.hand_landmarks:
            return False

        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            if hand_label == "Right":  # ← tay trái trên thực tế (mirror)
                dist = Distance_calc.calculate_distance(hand_landmarks[4], hand_landmarks[5])
                if dist <= self.touch_threshold_right:
                    # print (dist, self.touch_threshold_right)
                    if not self.last_frame_right_click:
                        self.last_frame_right_click = True
                        # print("Right Click")
                        return True
                else:
                    self.last_frame_right_click = False
        return False

    def left_click(self, result):
        if not result.hand_landmarks:
            return False

        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            if hand_label == "Right":  # ← tay trái trên thực tế
                distance = Distance_calc.calculate_distance(hand_landmarks[4], hand_landmarks[8])
                if distance <= self.touch_threshold:
                    if not self.last_frame_left_click:
                        self.last_frame_left_click = True
                        return True
                else:
                    # if distance > self.click_debounce_distance:
                    self.last_frame_left_click = False
        return False

    # Phương thức cập nhật động từ settings
    # def update_params(self, touch_threshold=None, click_debounce_distance=None):
    #     if touch_threshold is not None:
    #         self.touch_threshold = max(0.01, min(0.5, touch_threshold))
    #     if click_debounce_distance is not None:
    #         self.click_debounce_distance = max(0.05, min(1.0, click_debounce_distance))


# Hàm event_left_click (nếu vẫn dùng riêng)
def event_left_click(result):
    if not result.hand_landmarks:
        return False
    for i, hand_landmarks in enumerate(result.hand_landmarks):
        hand_label = result.handedness[i][0].category_name
        if hand_label == "Right":
            dist = Distance_calc.calculate_distance(hand_landmarks[4], hand_landmarks[8])
            if dist <= 0.05:  # ← nên thay bằng self.touch_threshold nếu dùng trong class
                return True
    return False