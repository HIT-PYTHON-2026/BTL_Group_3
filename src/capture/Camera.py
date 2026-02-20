import cv2

class Camera:
    def __init__(self, camera_index = 0):
        self.camera_index = camera_index
        self.camera = cv2.VideoCapture(camera_index)
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        if self.camera_index is None:
            print("Lỗi: Chưa có URL_SCREEN")
            exit()

    def read_frame(self):
        ret, frame = self.camera.read()
        if not ret:
            print("Không đọc được frame.")
            return None
        frame = cv2.flip(frame, 1)
        return frame

    def release(self):
        self.camera.release()
        cv2.destroyAllWindows()