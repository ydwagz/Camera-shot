import tkinter as tk

import cv2
from PIL import Image, ImageTk

CAMERA_INDEX = 0      
FRAME_DELAY_MS = 15    


class CameraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Camera Viewer")

        self.cap = cv2.VideoCapture(CAMERA_INDEX)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open the camera")


        self.label = tk.Label(root)
        self.label.pack()

        self.quit_button = tk.Button(root, text="Quit", command=self.close)
        self.quit_button.pack(pady=5)

        
        self.root.protocol("WM_DELETE_WINDOW", self.close)

        self.update_frame()

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)                      
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)    
            image = Image.fromarray(rgb)                    
            photo = ImageTk.PhotoImage(image)               
            self.label.config(image=photo)
            self.label.image = photo                        

        
        self.after_id = self.root.after(FRAME_DELAY_MS, self.update_frame)

    def close(self):
        self.root.after_cancel(self.after_id)  
        self.cap.release()                     
        self.root.destroy()                    


if __name__ == "__main__":
    root = tk.Tk()
    app = CameraApp(root)
    root.mainloop()