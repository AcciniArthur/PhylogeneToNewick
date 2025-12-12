import customtkinter as ctk
from tkinter import filedialog
from PIL import Image, ImageTk
from tkinterdnd2 import DND_FILES
import os


class ImageDropZone(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(
            master,
            width=500,
            height=350,
            border_width=2,
            border_color="gray"
        )

        self.pack_propagate(False)

        self.label = ctk.CTkLabel(
            self,
            text="Drop image here\nor\nClick 'Load Image'"
        )
        self.label.pack(expand=True)

        self.image = None

        # --- Drag & Drop ---
        self.drop_target_register(DND_FILES)
        self.dnd_bind("<<Drop>>", self.on_drop)

    def load_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")]
        )
        if path:
            self.display_image(path)

    def on_drop(self, event):
        # Windows ajoute parfois des {}
        path = event.data.strip("{}")

        if os.path.isfile(path):
            self.display_image(path)

    def display_image(self, path):
        img = Image.open(path)
        img.thumbnail((480, 330))
        self.image = ImageTk.PhotoImage(img)

        self.label.configure(image=self.image, text="")
