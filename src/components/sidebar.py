import customtkinter as ctk


class Sidebar(ctk.CTkFrame):
    def __init__(self, master, navigate_callback):
        super().__init__(master, width=200, corner_radius=0)

        self.navigate = navigate_callback
        self.grid_rowconfigure(10, weight=1)

        ctk.CTkButton(
            self,
            text="🏠 Home",
            command=lambda: self.navigate("home")
        ).grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")

        ctk.CTkButton(
            self,
            text="📄 Page 1",
            state="disabled"
        ).grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        ctk.CTkButton(
            self,
            text="📊 Page 2",
            state="disabled"
        ).grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        ctk.CTkButton(
            self,
            text="⚙️ Settings",
            command=lambda: self.navigate("settings")
        ).grid(row=11, column=0, padx=20, pady=20, sticky="ew")
