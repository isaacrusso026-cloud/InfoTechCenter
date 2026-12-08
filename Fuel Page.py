import tkinter as tk
import random

class FuelScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Fuel Status")
        self.root.geometry("1100x700")
        self.root.configure(bg="#07070c")

        self.max_fuel = 18.5
        self.current_fuel = 11.4

        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 14, "bold"),
                 fg="#c9a84c", bg="#07070c").pack(pady=(30, 5))

        tk.Label(root, text="FUEL STATUS", font=("Times New Roman", 36, "bold"),
                 fg="white", bg="#07070c").pack(pady=10)

        self.current_label = tk.Label(root, text="", font=("Times New Roman", 26, "bold"),
                                      fg="#00bfff", bg="#07070c")
        self.current_label.pack(pady=8)

        self.max_label = tk.Label(root, text="", font=("Times New Roman", 16),
                                  fg="#aaaaaa", bg="#07070c")
        self.max_label.pack()

        self.percent_label = tk.Label(root, text="", font=("Times New Roman", 22, "bold"),
                                      fg="#c9a84c", bg="#07070c")
        self.percent_label.pack(pady=10)

        self.bar_canvas = tk.Canvas(root, width=500, height=40, bg="#07070c", highlightthickness=0)
        self.bar_canvas.pack(pady=15)

        self.warning_label = tk.Label(root, text="", font=("Times New Roman", 14, "bold"),
                                      fg="#ff4444", bg="#07070c")
        self.warning_label.pack(pady=10)

        tk.Button(root, text="REFRESH", font=("Times New Roman", 12),
                  bg="#222", fg="white", command=self.update_display).pack(pady=20)

        self.update_display()

    def update_display(self):
        self.current_fuel = max(1, min(self.max_fuel, self.current_fuel + random.uniform(-0.3, 0.2)))
        percent = (self.current_fuel / self.max_fuel) * 100

        self.current_label.config(text=f"{self.current_fuel:.1f} Gallons Remaining")
        self.max_label.config(text=f"Tank Capacity: {self.max_fuel:.1f} Gallons")
        self.percent_label.config(text=f"{percent:.0f}% Full")

        if percent <= 15:
            self.warning_label.config(text="⚠ LOW FUEL WARNING")
        else:
            self.warning_label.config(text="")

        self.bar_canvas.delete("all")
        self.bar_canvas.create_rectangle(0, 5, 500, 35, fill="#222", outline="")
        fill = int(500 * (percent / 100))
        color = "#00bfff" if percent > 40 else "#c9a84c" if percent > 20 else "#c41e3a"
        self.bar_canvas.create_rectangle(0, 5, fill, 35, fill=color, outline="")
        self.bar_canvas.create_text(250, 20, text=f"{percent:.0f}%", fill="white",
                                    font=("Times New Roman", 12, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = FuelScreen(root)
    root.mainloop()