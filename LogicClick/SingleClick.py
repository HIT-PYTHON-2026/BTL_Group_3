import numpy as np
import Euclidean

def is_right_hand(hand_landmarks):
    """
    Trả về:
    - True  -> tay phải
    - False -> tay trái
    Có thể bị ngược tùy camera có lật ảnh không
    """
    # 3 điểm cố định
    wrist = np.array([  #Cổ tay
        hand_landmarks[0].x,
        hand_landmarks[0].y,
        hand_landmarks[0].z
    ])

    index_mcp = np.array([  #Ngón trỏ
        hand_landmarks[5].x,
        hand_landmarks[5].y,
        hand_landmarks[5].z
    ])

    pinky_mcp = np.array([  #Ngón út
        hand_landmarks[17].x,
        hand_landmarks[17].y,
        hand_landmarks[17].z
    ])

    # 2 vector trên lòng bàn tay
    v1 = index_mcp - wrist
    v2 = pinky_mcp - wrist

    # Vector pháp tuyến
    normal = np.cross(v1, v2)

    # Xác định tay phải / trái
    # (dấu có thể cần đảo tùy camera → test 1 lần)
    return normal[2] < 0

def count_fingers(hand_landmarks):
    new_hand_landmarks = hand_landmarks.copy()
    tip_ids = [4, 8, 12, 16, 20]
    fingers = []

    is_right = is_right_hand(hand_landmarks)

    #Kiểm tra khoảng cách từ gốc ngón út đến đầu ngón tay so với đến đầu ngón tay -1
    if (Euclidean.calculate_distance_2D(new_hand_landmarks[17], new_hand_landmarks[4]) >=
    Euclidean.calculate_distance_2D(new_hand_landmarks[17], new_hand_landmarks[3])):
        fingers.append(1)
    else:
        fingers.append(0)

    # Các ngón khác
    # Kiểm tra khoảng cách từ cổ tay đến đầu ngón tay so với đến đầu ngón tay -1
    for id in range(1, 5):
        if (Euclidean.calculate_distance_2D(new_hand_landmarks[0], new_hand_landmarks[tip_ids[id]]) >=
    Euclidean.calculate_distance_2D(new_hand_landmarks[0], new_hand_landmarks[tip_ids[id] - 1])):
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)

def right_click(hand_landmarks):
    if Euclidean.calculate_distance(hand_landmarks[4], hand_landmarks[8]) <= 0.05:
        return True
    else: return False

def left_click(hand_landmarks):
    if Euclidean.calculate_distance(hand_landmarks[4], hand_landmarks[12]) <= 0.05:
        return True
    else:
        return False