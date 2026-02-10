import time
from src.constant.Constant import Constant

class Drag:
    def __init__(self):
        self.last_click_time = None

    def update(self, click_event):
        current_time = time.time()
        if click_event:
            if self.last_click_time is None:
                self.last_click_time = current_time
                return False
            else:
                if (current_time - self.last_click_time) > Constant.DRAG_TIME:
                    return True
                else:
                    return False
        else:
            self.last_click_time = None
            return False