import sys
import tkinter as tk

import cv2
from PIL import Image, ImageTk

CAMERA_INDEX = 0
FRAME_DELAY_MS = 15
BOX_COLOR = (0, 255, 0)  # BGR -> green
BOX_THICKNESS = 2


class FaceTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Tracker")

        # CAP_DSHOW only exists on Windows; on Linux let OpenCV choose.
        if sys.platform == "win32":
            self.cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
        else:
            self.cap = cv2.VideoCapture(CAMERA_INDEX)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open the camera")

        # Load OpenCV's built-in face detector once.
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.face_detector = cv2.CascadeClassifier(cascade_path)
        if self.face_detector.empty():
            raise RuntimeError("Could not load the face detector file")

        self.label = tk.Label(root)
        self.label.pack()

        self.status = tk.Label(root, text="Faces: 0", font=("Arial", 14))
        self.status.pack(pady=5)

        tk.Button(root, text="Quit", command=self.close).pack(pady=5)
        self.root.protocol("WM_DELETE_WINDOW", self.close)

        self.update_frame()

    def detect_faces(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return self.face_detector.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
        )

    def draw_boxes(self, frame, faces):
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), BOX_COLOR, BOX_THICKNESS)
            cv2.putText(frame, "Face", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, BOX_COLOR, 2)

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            faces = self.detect_faces(frame)
            self.draw_boxes(frame, faces)
            self.status.config(text=f"Faces: {len(faces)}")

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            photo = ImageTk.PhotoImage(Image.fromarray(rgb))
            self.label.config(image=photo)
            self.label.image = photo

        self.after_id = self.root.after(FRAME_DELAY_MS, self.update_frame)

    def close(self):
        self.root.after_cancel(self.after_id)
        self.cap.release()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = FaceTrackerApp(root)
    root.mainloop()