from src.actions import Finger_count

class Move:
    def __init__(self, smoothing):
        self.smoothing = smoothing

    def get_move_to(self, result):
        finger_count_right = Finger_count.count_finger_right(result)
        cursor_x = cursor_y = None

        if not result.hand_landmarks:
            return None, None

        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            # Tay phải điều khiển chuột (bị ngược do đang lật ngang gương)
            if hand_label == "Left":
                if finger_count_right < 1:
                    break
                cursor_x, cursor_y = self.smoothing.smooth(hand_landmarks)
        return cursor_x, cursor_y