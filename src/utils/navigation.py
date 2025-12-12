class NavigationManager:
    def __init__(self, container):
        self.pages = {}

    def register(self, name, page):
        self.pages[name] = page
        page.grid(row=0, column=0, sticky="nsew")

    def show(self, name):
        self.pages[name].tkraise()
