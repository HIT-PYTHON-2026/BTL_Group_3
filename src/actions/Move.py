from src.movement.Smoothing import Smoothing
from src.actions import Finger_count

class Move:
    def __init__(self, smoothing: Smoothing):
        self.smoothing = smoothing

    def get_move_to(self, result):
        finger_count_right = Finger_count.count_finger_right(result)
        cursor_x = cursor_y = None

        if not result.hand_landmarks:
            return None, None

        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            # Tay phải điều khiển chuột (lưu ý: bị ngược do mirror camera)
            if hand_label == "Left":  # ← tay phải trên thực tế
                if finger_count_right < 5:  # chỉ di chuyển khi đủ ngón (tùy logic của bạn)
                    break
                cursor_x, cursor_y = self.smoothing.smooth(hand_landmarks)
                break  # chỉ xử lý 1 tay điều khiển

        return cursor_x, cursor_y