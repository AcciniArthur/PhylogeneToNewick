# src/pages/settings.py
import customtkinter as ctk


class SettingsPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        wrapper = ctk.CTkFrame(self)
        wrapper.grid(row=0, column=0, sticky="nsew", padx=40, pady=40)

        ctk.CTkLabel(
            wrapper,
            text="Settings",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            wrapper,
            text="Settings page works 🎉",
            font=ctk.CTkFont(size=16)
        ).pack()
