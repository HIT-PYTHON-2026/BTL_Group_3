from src.actions.Scroll import Scroll
from src.actions import SingleClick
from src.actions.Drag import Drag

class State:
    def __init__(self):
        self.drag = Drag()
        self.scroll = Scroll()
        self.mode = "click"

    def is_scroll_mode(self,result):
        if (self.scroll.is_scroll(result)):
            return True
        return False

    def is_drag_mode(self,result):
        if SingleClick.event_left_click(result):
            if self.drag.update(True):
                return True
        else:
            self.drag.update(False)
        return False

    def get_mode(self,result):
        if self.is_scroll_mode(result):
            self.mode = "scroll"
        elif self.is_drag_mode(result):
            self.mode = "drag"
        else:
            self.mode = "click"

        return self.mode