from src.actions import Distance_calc
from src.config.Constant import Constant

class Snap:
    def __init__(self):
        self.last_frame = False

    def is_snap(self, result):
        if not result.hand_landmarks:
            return False

        sum_finger = 0

        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            if hand_label == "Right":  # ← tay trái trên thực tế (mirror)
                if (Distance_calc.calculate_distance(hand_landmarks[17], hand_landmarks[4]) >=
                        Distance_calc.calculate_distance(hand_landmarks[17], hand_landmarks[3])):
                    sum_finger += 1
                if (Distance_calc.calculate_distance(hand_landmarks[0], hand_landmarks[20]) >=
                        Distance_calc.calculate_distance(hand_landmarks[0], hand_landmarks[18])):
                    sum_finger += 1
        if (sum_finger == 2):
            if (self.last_frame == False):
                self.last_frame = True
                return True
        return False
