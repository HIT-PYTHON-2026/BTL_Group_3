class Constant:
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),  # Ngón cái
        (0, 5), (5, 6), (6, 7), (7, 8),  # Ngón trỏ
        (5, 9), (9, 13), (13, 17), (0, 17),  # Lòng bàn tay
        (9, 10), (10, 11), (11, 12),  # Ngón giữa
        (13, 14), (14, 15), (15, 16),  # Ngón áp út
        (17, 18), (18, 19), (19, 20)  # Ngón út
    ]
    min_hand_detection_confidence = 0.7
    min_hand_presence_confidence = 0.5
    min_tracking_confidence = 0.7

    DRAG_TIME = 0.5

    MAX_SCROLL = 300
    MIN_SCROLL = 30

    threshold_double_click = 0.3        # Ngưỡng double click
    THRESHOLD_LEFT_CLICK = 0.05         #Ngưỡng chuột trái (0->1)
    THRESHOLD_RIGHT_CLICK = 0.03        # Ngưỡng chuột phải (0->1)

    THRESHOLD_SMOOTH = 0.2  #Làm mượt
    GAIN = 4    # độ nhạy
    SCREEN_WIDTH = 1200
    SCREEN_HEIGHT = 800
    # Độ lớn con chuột (chưa có)