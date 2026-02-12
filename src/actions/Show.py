import time
import cv2
from src.actions import Finger_count

class Show:
    def __init__(self):
        self.frame = None
        self.prev_frame_time = time.time()

    def set_frame(self, frame):
        self.frame = frame

    def draw_finger_count(self, result):
        finger_count_right = Finger_count.count_finger_right(result)
        finger_count_left = Finger_count.count_finger_left(result)

        cv2.putText(self.frame, f"Fingers_right: {finger_count_right}", (10, 70),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
        cv2.putText(self.frame, f"Fingers_left: {finger_count_left}", (10, 120),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

    def draw_fps(self):
        curr_time = time.time()
        fps = 1 / (curr_time - self.prev_frame_time) if curr_time > self.prev_frame_time else 0
        self.prev_frame_time = curr_time
        cv2.putText(self.frame, f"FPS: {int(fps)}", (10, 30),
                    cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

    def draw_scroll_size(self):
        h, w, _ = self.frame.shape

        line1_y = int(0.3 * h)
        line2_y = int(0.7 * h)

        cv2.line(self.frame, (0, line1_y), (w, line1_y), (0, 255, 255), 2)
        cv2.line(self.frame, (0, line2_y), (w, line2_y), (0, 255, 255), 2)

    def show(self):
        cv2.imshow("Hand Mouse Control", self.frame)
    
    def get_frame(self):
        return self.frame
