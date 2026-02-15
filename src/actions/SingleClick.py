from src.actions import Distance_calc
from src.config.Constant import Constant

class SingleClick:
    def __init__(self):
        self.last_frame_left_click = False
        self.last_frame_right_click = False

    def right_click(self, result):
        if result.hand_landmarks:
            for i, hand_landmarks in enumerate(result.hand_landmarks):
                hand_label = result.handedness[i][0].category_name
                # Bị ngược do đang lật ngang gương
                if hand_label == "Right":
                    if (Distance_calc.calculate_distance(hand_landmarks[4], hand_landmarks[5]) <= Constant.THRESHOLD_RIGHT_CLICK):
                        if (self.last_frame_right_click == False):
                            self.last_frame_right_click = True
                            print("Right Click")
                            return True
                    else:
                        self.last_frame_right_click = False # mở tay ra thì reset trạng thái
        return False

    def left_click(self, result):
        if result.hand_landmarks:
            for i, hand_landmarks in enumerate(result.hand_landmarks):
                hand_label = result.handedness[i][0].category_name
                # Bị ngược do đang lật ngang gương
                if hand_label == "Right":
                    distance = Distance_calc.calculate_distance(hand_landmarks[4], hand_landmarks[8])
                    if (distance <= Constant.THRESHOLD_LEFT_CLICK):
                        if (self.last_frame_left_click == False):
                            self.last_frame_left_click = True
                            return True
                    else:
                        # if (distance > 0.05):
                        self.last_frame_left_click = False
        return False

def event_left_click( result):
    if result.hand_landmarks:
        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            # Bị ngược do đang lật ngang gương
            if hand_label == "Right":
                if (Distance_calc.calculate_distance(hand_landmarks[4], hand_landmarks[8]) <= Constant.THRESHOLD_LEFT_CLICK):
                        return True
    return False