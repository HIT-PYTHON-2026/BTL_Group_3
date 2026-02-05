def get_hand_connections():
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),  # Ngón cái
        (0, 5), (5, 6), (6, 7), (7, 8),  # Ngón trỏ
        (5, 9), (9, 13), (13, 17), (0, 17),  # Lòng bàn tay
        (9, 10), (10, 11), (11, 12),  # Ngón giữa
        (13, 14), (14, 15), (15, 16),  # Ngón áp út
        (17, 18), (18, 19), (19, 20)  # Ngón út
    ]
    return HAND_CONNECTIONS