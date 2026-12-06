import tkinter as tk

import cv2
from PIL import Image, ImageTk

CAMERA_INDEX = 0       # 0 = first camera, 1 = second, ...
FRAME_DELAY_MS = 15    # wait between frames (~60 fps max)


class CameraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Camera Viewer")

        # Open the camera. CAP_DSHOW makes it start much faster on Windows.
        self.cap = cv2.VideoCapture(CAMERA_INDEX)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open the camera")

        # The Label is where each frame gets drawn.
        self.label = tk.Label(root)
        self.label.pack()

        self.quit_button = tk.Button(root, text="Quit", command=self.close)
        self.quit_button.pack(pady=5)

        # Run self.close when the window's X button is clicked.
        self.root.protocol("WM_DELETE_WINDOW", self.close)

        self.update_frame()  # start the frame loop

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)                      # mirror, like a selfie cam
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)    # BGR -> RGB
            image = Image.fromarray(rgb)                    # numpy array -> Pillow image
            photo = ImageTk.PhotoImage(image)               # Pillow image -> tkinter image
            self.label.config(image=photo)
            self.label.image = photo                        # keep a reference!

        # Schedule this same method to run again.
        self.after_id = self.root.after(FRAME_DELAY_MS, self.update_frame)

    def close(self):
        self.root.after_cancel(self.after_id)  # stop the frame loop
        self.cap.release()                     # turn the camera off
        self.root.destroy()                    # close the window


if __name__ == "__main__":
    root = tk.Tk()
    app = CameraApp(root)
    root.mainloop()