import math

def calculate_distance(landmark1, landmark2):
    if landmark1 is None or landmark2 is None:
        return None

    lx = (landmark1.x - landmark2.x) ** 2
    ly = (landmark1.y - landmark2.y) ** 2
    lz = (landmark1.z - landmark2.z) ** 2
    distance = math.sqrt(lx + ly + lz)
    return distance

def calculate_distance_2D(landmark1, landmark2):
    if landmark1 is None or landmark2 is None:
        return None

    lx = (landmark1.x - landmark2.x) ** 2
    ly = (landmark1.y - landmark2.y) ** 2
    distance = math.sqrt(lx + ly)
    return distance

def calculate_threshold(hand_landmarks):
    index_mcp = hand_landmarks[5]        #Gốc ngón trỏ
    pinky_mcp = hand_landmarks[17]       #Gốc ngón út
    return calculate_distance(index_mcp, pinky_mcp)

#Không dùng chuẩn hóa khi đo khoảng cách
def normalize(hand_landmarks):
    new_hand_landmarks = hand_landmarks.copy()
    threshold = calculate_threshold(new_hand_landmarks)
    thumb = new_hand_landmarks[0]
    for landmark in new_hand_landmarks:
        landmark.x -= thumb.x
        landmark.y -= thumb.y
        landmark.z -= thumb.z

    for landmark in new_hand_landmarks:
        landmark.x /= threshold
        landmark.y /= threshold
        landmark.z /= threshold
    return new_hand_landmarks