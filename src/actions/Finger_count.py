from src.actions import Distance_calc

def count_fingers(hand_landmarks):
    tip_ids = [4, 8, 12, 16, 20]
    fingers = []


    #Kiểm tra khoảng cách từ gốc ngón út đến đầu ngón tay so với đến đầu ngón tay - 1
    if (Distance_calc.calculate_distance(hand_landmarks[17], hand_landmarks[4]) >=
    Distance_calc.calculate_distance(hand_landmarks[17], hand_landmarks[3])):
        fingers.append(1)
    else:
        fingers.append(0)

    # Các ngón khác
    # Kiểm tra khoảng cách từ cổ tay đến đầu ngón tay so với đến đầu ngón tay - 2
    for id in range(1, 5):
        if (Distance_calc.calculate_distance(hand_landmarks[0], hand_landmarks[tip_ids[id]]) >=
    Distance_calc.calculate_distance(hand_landmarks[0], hand_landmarks[tip_ids[id] - 2])):
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)

def count_finger_right(result):
    finger_count = 0
    if result.hand_landmarks:
        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            # Bị ngược do đang lật ngang gương
            if hand_label == "Left":
                finger_count = count_fingers(hand_landmarks)
    return finger_count

def count_finger_left(result):
    finger_count = 0
    if result.hand_landmarks:
        for i, hand_landmarks in enumerate(result.hand_landmarks):
            hand_label = result.handedness[i][0].category_name
            # Bị ngược do đang lật ngang gương
            if hand_label == "Right":
                finger_count = count_fingers(hand_landmarks)
    return finger_count

# Ngược do lật gương
def is_right_hand(result):
    if result.handedness:
        for hand in result.handedness:
            label = hand[0].category_name  # "Left" hoặc "Right"
            if label == "Left":  # do lật gương
                return True
    return False


def is_left_hand(result):
    if result.handedness:
        for hand in result.handedness:
            label = hand[0].category_name
            if label == "Right":  # do lật gương
                return True
    return False