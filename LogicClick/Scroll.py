import math

class Scroll:
    threshold = 0.015
    max_scroll = 300
    min_scroll = 30

    def __init__(self):
        self.y = None

    def scroll(self, landmark):
        if self.y is None:
            self.y = landmark.y
            return 0
        else:
            if abs(landmark.y - self.y) <= self.threshold:
                self.y = landmark.y
                return 0
            else:
                return
