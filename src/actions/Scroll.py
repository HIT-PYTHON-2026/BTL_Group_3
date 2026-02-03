class Scroll:
    max_scroll = 300
    min_scroll = 30

    def scroll(self, y):  # y từ 0 -> 1
        line1 = 0.3
        line2 = 0.7

        # vùng giữa
        if line1 <= y <= line2:
            return 0

        # vùng trên (scroll lên)
        if y < line1:
            ratio = (line1 - y) / line1
            value = ratio * (self.max_scroll - self.min_scroll) + self.min_scroll
            return value

        # vùng dưới (scroll xuống)
        if y > line2:
            ratio = (y - line2) / (1 - line2)
            value = ratio * (self.max_scroll - self.min_scroll) + self.min_scroll
            return -value
