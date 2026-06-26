import cv2

from .config import CAMERA_URL, WINDOW_NAME


class Camera:

    def __init__(self):

        print("Initializing Camera...")

        self.url = CAMERA_URL

        self.cap = None

    def connect(self):

        print("Connecting to camera...")

        self.cap = cv2.VideoCapture(self.url)

        if not self.cap.isOpened():
            raise Exception("Could not connect to the camera.")

        print("Camera Connected Successfully!")

    def read(self):

        ret, frame = self.cap.read()

        return ret, frame

    def release(self):

        if self.cap:
            self.cap.release()

        cv2.destroyAllWindows()