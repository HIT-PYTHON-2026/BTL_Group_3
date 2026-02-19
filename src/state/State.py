from src.actions.Scroll import Scroll
from src.actions import SingleClick
from src.actions.Drag import Drag
from src.actions import Finger_count
from src.actions import Distance_calc

class State:
    def __init__(self):
        self.drag = Drag()
        self.scroll = Scroll()
        self.mode = "click"

    def is_scroll_mode(self,result):
        if self.scroll.is_scroll(result):
            return True
        return False

    def is_drag_mode(self,result):
        if SingleClick.event_left_click(result):
            if self.drag.update(True):
                return True
        else:
            self.drag.update(False)
        return False

    def is_click_mode(self,result):
        # Có tay trái
        if Finger_count.is_left_hand(result):
            return True
        return False




    def get_mode(self,result):
        if self.is_scroll_mode(result):
            self.mode = "scroll"
        elif self.is_drag_mode(result):
            self.mode = "drag"
        elif self.is_click_mode(result):
            self.mode = "click"
        else:
            self.mode = "sleep"

        return self.mode