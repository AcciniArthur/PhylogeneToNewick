import customtkinter as ctk
from src.components.image_dropzone import ImageDropZone


class HomePage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        title = ctk.CTkLabel(
            self,
            text="Home",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=20)

        self.dropzone = ImageDropZone(self)
        self.dropzone.pack(pady=20)

        ctk.CTkButton(
            self,
            text="Load Image",
            command=self.dropzone.load_image
        ).pack()
