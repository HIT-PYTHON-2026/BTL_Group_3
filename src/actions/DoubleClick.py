import time
from src.constant.Constant import Constant

class DoubleClick:
    #Khởi tạo object ở đầu chương trình trước, chỉ khởi tạo 1 lần duy nhất cho toàn bộ chương trình
    def __init__(self, threshold=None):
        if threshold is None:
            self.threshold = Constant.threshold_double_click
        else:
            self.threshold = threshold
        self.last_click_time = None

    # Cách dùng: nếu frame hiện tại là click và frame trước đó là không click thì mới gọi hàm, nếu không sẽ bị lỗi
    def update(self, click_event):
        current_time = time.time()
        #Return True = double click, ngược lại thì không
        if not click_event:
            return False

        # click đầu tiên
        if self.last_click_time is None:
            self.last_click_time = current_time
            return False

        # click thứ hai
        delta = current_time - self.last_click_time
        # print (delta)

        if delta <= self.threshold:
            self.last_click_time = current_time
            return True
        else:
            # quá thời gian
            self.last_click_time = current_time
            return False
