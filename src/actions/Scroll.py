from src.actions import Finger_count
from src.config.Constant import Constant
from src.actions import Distance_calc

class Scroll:
    max_scroll = Constant.MAX_SCROLL
    min_scroll = Constant.MIN_SCROLL

    def is_scroll(self, result):
        thumb = False
        if result.hand_landmarks:
            for i, hand_landmarks in enumerate(result.hand_landmarks):
                hand_label = result.handedness[i][0].category_name
                # Bị ngược do đang lật ngang gương
                if hand_label == "Left":
                    # Kiểm tra khoảng cách từ gốc ngón út đến đầu ngón tay so với đến đầu ngón tay - 1
                    if (Distance_calc.calculate_distance(hand_landmarks[17], hand_landmarks[4]) >=
                        Distance_calc.calculate_distance(hand_landmarks[17], hand_landmarks[3])):
                        thumb = True

        count_right_finger = Finger_count.count_finger_right(result)
        if thumb and (count_right_finger == 1) and (not Finger_count.is_left_hand(result)):
            return True
        return False

    def scroll(self, result):
        y = None

        # Lấy y của đầu ngón cái
        if result.hand_landmarks:
            for i, hand_landmarks in enumerate(result.hand_landmarks):
                hand_label = result.handedness[i][0].category_name

                if hand_label == "Left":  # tay điều khiển scroll
                    thumb = hand_landmarks[4]
                    y = thumb.y
                    break

        # Không có tay thì không scroll
        if y is None:
            return 0

        line1 = 1 / 3
        line2 = 2 / 3

        # Vùng an toàn (ở giữa)
        if line1 <= y <= line2:
            return 0

        # Vùng trên (scroll lên)
        if y < line1:
            ratio = (line1 - y) / line1  # 0 → 1
            value = ratio * (self.max_scroll - self.min_scroll) + self.min_scroll
            return int(value)

        # Vùng dưới (scroll xuống)
        if y > line2:
            ratio = (y - line2) / (1 - line2)
            value = ratio * (self.max_scroll - self.min_scroll) + self.min_scroll
            return int(-value)

