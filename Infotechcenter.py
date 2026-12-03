import tkinter as tk
from datetime import datetime
import random

class WelcomeScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface")
        self.root.geometry("1100x650")
        self.root.configure(bg="#07070c")

        # Center window at start
        self.root.update_idletasks()
        width = 1100
        height = 650
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

        # Background canvas
        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Stars
        for _ in range(140):
            x = random.randint(0, 1600)
            y = random.randint(0, 1000)
            size = random.choice([1, 1, 2])
            color = random.choice(["#2a2a35", "#3a3a48", "#1f1f2a"])
            self.canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")

        self.top_line = None
        self.bottom_line = None

        # Header
        self.header = tk.Label(
            root,
            text="GALACTIC DEFENSE FORCE",
            font=("Times New Roman", 16, "bold"),
            fg="#c9a84c",
            bg="#07070c"
        )
        self.header.place(relx=0.5, rely=0.10, anchor="center")

        # Main Greeting (Big)
        self.greeting_label = tk.Label(
            root,
            text="",
            font=("Times New Roman", 54, "bold"),
            fg="#e8e6e3",
            bg="#07070c"
        )
        self.greeting_label.place(relx=0.5, rely=0.30, anchor="center")

        # Subtitle
        self.subtitle = tk.Label(
            root,
            text="Welcome back, Operative",
            font=("Times New Roman", 24),
            fg="#a89b6a",
            bg="#07070c"
        )
        self.subtitle.place(relx=0.5, rely=0.42, anchor="center")

        # Time
        self.time_label = tk.Label(
            root,
            text="",
            font=("Times New Roman", 20),
            fg="#6d7a8c",
            bg="#07070c"
        )
        self.time_label.place(relx=0.5, rely=0.52, anchor="center")

        # Engage Button
        self.engage_btn = tk.Button(
            root,
            text="  ENGAGE SYSTEMS  ",
            font=("Times New Roman", 15, "bold"),
            bg="#1a120a",
            fg="#c9a84c",
            activebackground="#2a1f12",
            activeforeground="#e8c96a",
            relief="flat",
            bd=0,
            padx=35,
            pady=12,
            cursor="hand2",
            command=self.on_engage
        )
        self.engage_btn.place(relx=0.5, rely=0.68, anchor="center")

        # Footer
        self.footer = tk.Label(
            root,
            text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
            font=("Times New Roman", 11),
            fg="#4a4535",
            bg="#07070c"
        )
        self.footer.place(relx=0.5, rely=0.91, anchor="center")

        # Bind resize
        self.canvas.bind("<Configure>", self.on_resize)

        self.update_greeting()
        self.update_time()

    def on_resize(self, event=None):
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        if self.top_line:
            self.canvas.delete(self.top_line)
        if self.bottom_line:
            self.canvas.delete(self.bottom_line)

        margin = int(width * 0.08)
        self.top_line = self.canvas.create_rectangle(
            margin, 35, width - margin, 38,
            fill="#8a7340", outline=""
        )
        self.bottom_line = self.canvas.create_rectangle(
            margin, height - 35, width - margin, height - 32,
            fill="#8a7340", outline=""
        )

    def get_greeting(self):
        hour = datetime.now().hour
        if 5 <= hour < 12:
            return "Good Morning"
        elif 12 <= hour < 17:
            return "Good Afternoon"
        else:
            return "Good Evening"

    def update_greeting(self):
        self.greeting_label.config(text=self.get_greeting())
        self.root.after(60000, self.update_greeting)

    def update_time(self):
        current = datetime.now().strftime("%A, %B %d  •  %I:%M %p")
        self.time_label.config(text=current)
        self.root.after(1000, self.update_time)

    def on_engage(self):
        print("Systems engaged → Proceeding to main interface...")

if __name__ == "__main__":
    root = tk.Tk()
    app = WelcomeScreen(root)
    root.mainloop()