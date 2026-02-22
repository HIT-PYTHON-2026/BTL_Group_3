import cv2
import pyautogui
import os

from dotenv import load_dotenv
from src.actions.DoubleClick import DoubleClick
from src.actions.Drag import Drag
from src.capture.Camera import Camera
from src.movement.Smoothing import Smoothing
from src.movement.ScreenMapper import ScreenMapper
from src.actions.Scroll import Scroll
from src.capture.Hand_initializer import HandInitializer
from src.actions.Show import Show
from src.actions.SingleClick import SingleClick
from src.state.State import State
from src.actions.Move import Move
from src.config.Constant import Constant
from src.actions.Snap import Snap

doubleClick = DoubleClick()
state = State()
drag = Drag()
scroll = Scroll()
screenMapper = ScreenMapper()
w, h = screenMapper.get_screen()
smoothing = Smoothing(Constant.THRESHOLD_SMOOTH, w, h)
move = Move(smoothing)
singleClick = SingleClick()
show = Show()
snap = Snap()

# Tắt failsafe pyautogui (cẩn thận, chỉ dùng trong test)
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.01  # Giảm độ trễ nhỏ

landmarker = HandInitializer()

def main():
    load_dotenv()
    camera = Camera(os.getenv("URL_SCREEN", 0))

    print("=" * 60)
    print("HAND TRACKING MOUSE CONTROL")
    print("Nhấn 'q' để thoát")
    print("=" * 60)

    mode = None

    while True:
        frame = camera.read_frame()
        if frame is None:
            break

        show.set_frame(frame)  # Đưa frame cần vẽ vào

        # Detect bàn tay lấy lanmarks
        result = landmarker.detect(frame)

        # Vẽ landmarks
        landmarker.draw_hand_landmarks(result, frame)

        # Lấy state mode
        last_mode = mode
        mode = state.get_mode(result)
        # print (mode)
        if  mode != "drag" and last_mode == "drag":
            pyautogui.mouseUp()

        if mode == "click":
            #Snap
            if snap.is_snap(result):
                img = pyautogui.screenshot()
                img.save("screenshot.png")
                print ("snap")
                print("Save at:", os.getcwd())
            # Click
            elif singleClick.right_click(result):
                pyautogui.click(button="right")
            elif singleClick.left_click(result):
                # Kiểm tra có double click trước hay không
                if doubleClick.update(True):
                    pyautogui.doubleClick()
                    # print ("Double Click")
                else:
                    pyautogui.click(button="left")
                    # print ("Left Click")
            # Move
            cursor_x, cursor_y = move.get_move_to(result)
            if (cursor_x is not None) and (cursor_y is not None):
                pyautogui.moveTo(cursor_x, cursor_y)

        elif mode == "drag":
            if last_mode != "drag":
                pyautogui.mouseDown()
            else:
                # Move
                cursor_x, cursor_y = move.get_move_to(result)
                if (cursor_x is not None) and (cursor_y is not None):
                    pyautogui.moveTo(cursor_x, cursor_y)
        elif mode == "scroll":
            value = scroll.scroll(result)
            # Vẽ vùng scroll
            show.draw_scroll_size()
            pyautogui.scroll(value)
        else:
            pass
        # print (mode)
        # Hiển thị số ngón + FPS
        show.draw_finger_count(result)  # Vẽ số ngón tay lên frame vừa đưa vào
        show.draw_fps()                 # Vẽ số FPS lên frame vừa đưa vào
        show.show()                     # Hiển thị frame đó lên màn hình
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Giải phóng
    camera.release()
    landmarker.close()
    print("Chương trình đã dừng. Tài nguyên đã giải phóng.")


if __name__ == "__main__":
    main()