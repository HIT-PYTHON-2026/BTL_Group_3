if (mode != "drag"):
    if (finger_count_left == 1) and (finger_count_right == 1):
        mode = "scroll"
    else:
        mode = "move"

# Move or Drag mode
if (mode != "scroll"):
    # Logic move của chuột
    for i, hand_landmarks in enumerate(result.hand_landmarks):
        hand_label = result.handedness[i][0].category_name
        # Tay phải điều khiển chuột (bị ngược do đang lật ngang gương)
        if hand_label == "Left":
            if (finger_count_right < 5): continue

            # Tọa độ chuột cần đi đến
            cursor_x, cursor_y = smoothing.smooth(hand_landmarks)

            # Di chuyển chuột
            pyautogui.moveTo(cursor_x, cursor_y)

        # Logic click ở tay trái (ngược do đang lật ngang)
        elif hand_label == "Right":
            # Move mode
            if mode == "move":
                # Cần kiểm tra xem frame trước có phải right click không, phải chuyển trạng thái từ False -> True 2 lần thì mới tính là double click
                if (SingleClick.left_click(hand_landmarks)):
                    # Drag mode: on
                    if (drag.update(True, datetime.now())):
                        mode = "drag"
                        pyautogui.mouseDown()

                    # Left Click
                    elif (last_frame_left_click == False):
                        last_frame_left_click = True
                        print("Left Click")
                        pyautogui.click(button="left")
                        # print (Euclidean.calculate_distance(hand_landmarks[4], hand_landmarks[8]))
                        if (doubleClick.update(True, datetime.now())):
                            print("Double Click")
                            pyautogui.doubleClick()
                else:
                    last_frame_left_click = False

                # Logic right click
                if (SingleClick.right_click(hand_landmarks)):
                    if (last_frame_right_click == False):
                        last_frame_right_click = True
                        print("Right Click")
                        pyautogui.click(button="right")
                else:
                    last_frame_right_click = False

            # Drag mode: off
            else:
                # Không left click nữa thì off
                if not (SingleClick.left_click(hand_landmarks)):
                    pyautogui.mouseUp()
                    mode = "move"

# Scroll mode
else:
    h, w, _ = frame.shape

    line1_y = int((3 / 10) * h)
    line2_y = int((7 / 10) * h)

    # Vẽ 2 đường ngang màu vàng
    cv2.line(frame, (0, line1_y), (w, line1_y), (0, 255, 255), 2)
    cv2.line(frame, (0, line2_y), (w, line2_y), (0, 255, 255), 2)

    y_hand = 0
    for i, hand_landmarks in enumerate(result.hand_landmarks):
        hand_label = result.handedness[i][0].category_name
        # Tay phải điều khiển chuột (bị ngược do đang lật ngang gương)
        if hand_label == "Left":
            # Đầu ngón cái
            y_hand = hand_landmarks[4].y

    print(scroll.scroll(y_hand))