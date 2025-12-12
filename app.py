from tkinterdnd2 import TkinterDnD
import customtkinter as ctk

from src.components.sidebar import Sidebar
from src.pages.home import HomePage
from src.pages.settings import SettingsPage
from src.utils.navigation import NavigationManager

# CustomTkinter config
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()

        self.title("PhilogeneToNewick")
        self.geometry("1200x800")

        # Layout racine
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Sidebar
        self.sidebar = Sidebar(self, self.on_navigate)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        # Container principal
        self.container = ctk.CTkFrame(self)
        self.container.grid(row=0, column=1, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # Navigation
        self.nav = NavigationManager(self.container)
        self.nav.register("home", HomePage(self.container))
        self.nav.register("settings", SettingsPage(self.container))

        self.nav.show("home")

    def on_navigate(self, page_name):
        self.nav.show(page_name)


if __name__ == "__main__":
    App().mainloop()
