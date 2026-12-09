import tkinter as tk
import random

class FuelScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Fuel")
        self.root.geometry("1200x780")
        self.root.configure(bg="#07070c")

        # ========== SETTINGS ==========
        self.max_fuel = 18.5
        self.current_fuel = 11.4
        self.fuel_price = 3.49
        # ==============================

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 15, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.06, anchor="center")

        tk.Label(root, text="FUEL STATUS", font=("Times New Roman", 40, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.14, anchor="center")

        self.current_label = tk.Label(root, text="", font=("Times New Roman", 26, "bold"),
                                      fg="#00bfff", bg="#07070c")
        self.current_label.place(relx=0.5, rely=0.24, anchor="center")

        self.max_label = tk.Label(root, text="", font=("Times New Roman", 17),
                                  fg="#8a9bb0", bg="#07070c")
        self.max_label.place(relx=0.5, rely=0.30, anchor="center")

        self.percent_label = tk.Label(root, text="", font=("Times New Roman", 22, "bold"),
                                      fg="#c9a84c", bg="#07070c")
        self.percent_label.place(relx=0.5, rely=0.36, anchor="center")

        self.bar_canvas = tk.Canvas(root, width=600, height=48, bg="#07070c", highlightthickness=0)
        self.bar_canvas.place(relx=0.5, rely=0.44, anchor="center")

        self.price_label = tk.Label(root, text="", font=("Times New Roman", 18),
                                    fg="#a89b6a", bg="#07070c")
        self.price_label.place(relx=0.5, rely=0.53, anchor="center")

        self.cost_label = tk.Label(root, text="", font=("Times New Roman", 20, "bold"),
                                   fg="#00bfff", bg="#07070c")
        self.cost_label.place(relx=0.5, rely=0.59, anchor="center")

        self.range_label = tk.Label(root, text="", font=("Times New Roman", 16),
                                    fg="#8a9bb0", bg="#07070c")
        self.range_label.place(relx=0.5, rely=0.65, anchor="center")

        self.warning_label = tk.Label(root, text="", font=("Times New Roman", 15, "bold"),
                                      fg="#ff4444", bg="#07070c")
        self.warning_label.place(relx=0.5, rely=0.71, anchor="center")

        tk.Button(root, text="  REFRESH  ", font=("Times New Roman", 13),
                  bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=18, pady=7,
                  command=self.update_display).place(relx=0.40, rely=0.80, anchor="center")

        tk.Button(root, text="  RETURN  ", font=("Times New Roman", 13, "bold"),
                  bg="#1a120a", fg="#c9a84c", relief="flat", padx=18, pady=7,
                  command=self.root.destroy).place(relx=0.60, rely=0.80, anchor="center")

        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 11), fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.91, anchor="center")

        self.canvas.bind("<Configure>", self.draw_lines)
        self.update_display()

    def draw_lines(self, event=None):
        for item in self.decor:
            self.canvas.delete(item)
        self.decor.clear()

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        m = 20

        self.decor.append(self.canvas.create_rectangle(m, 12, w-m, 16, fill="#c41e3a", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+45, 22, w-m-45, 26, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+90, 32, w-m-90, 36, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+90, h-36, w-m-90, h-32, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+45, h-26, w-m-45, h-22, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m, h-16, w-m, h-12, fill="#c41e3a", outline=""))

    def update_display(self):
        self.current_fuel = max(0.8, min(self.max_fuel, self.current_fuel + random.uniform(-0.2, 0.12)))

        percent = (self.current_fuel / self.max_fuel) * 100
        gallons_to_fill = self.max_fuel - self.current_fuel
        cost_to_fill = gallons_to_fill * self.fuel_price
        est_range = self.current_fuel * 26

        self.current_label.config(text=f"{self.current_fuel:.1f} Gallons Remaining")
        self.max_label.config(text=f"Tank Capacity: {self.max_fuel:.1f} Gallons")
        self.percent_label.config(text=f"{percent:.0f}% Full")
        self.price_label.config(text=f"Local Fuel Price: ${self.fuel_price:.2f} / gallon")
        self.cost_label.config(text=f"Cost to Fill Tank: ${cost_to_fill:.2f}")
        self.range_label.config(text=f"Estimated Range: ≈ {est_range:.0f} miles")

        if percent <= 12:
            self.warning_label.config(text="⚠ CRITICAL FUEL LEVEL — REFUEL IMMEDIATELY")
        elif percent <= 25:
            self.warning_label.config(text="⚠ LOW FUEL WARNING")
        else:
            self.warning_label.config(text="")

        # Draw bar
        self.bar_canvas.delete("all")
        bar_w = 560
        bar_h = 36
        x = 20
        y = 6

        self.bar_canvas.create_rectangle(x, y, x + bar_w, y + bar_h, fill="#1a1a24", outline="#333")

        fill_w = int(bar_w * (percent / 100))
        if percent > 50:
            color = "#00bfff"
        elif percent > 25:
            color = "#c9a84c"
        else:
            color = "#c41e3a"

        self.bar_canvas.create_rectangle(x, y, x + fill_w, y + bar_h, fill=color, outline="")
        self.bar_canvas.create_text(x + bar_w // 2, y + bar_h // 2, text=f"{percent:.0f}%",
                                    fill="white", font=("Times New Roman", 14, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = FuelScreen(root)
    root.mainloop()