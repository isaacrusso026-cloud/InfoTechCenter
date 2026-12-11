import tkinter as tk
import random
import math

class FuelScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Fuel")
        self.root.geometry("1300x860")
        self.root.configure(bg="#07070c")

        # ========== SETTINGS ==========
        self.fuel_type = "Unleaded 87"

        self.max_fuel = {
            "Unleaded 87": 18.5,
            "Diesel": 18.5,
            "Electricity": 82
        }

        self.current_fuel = {
            "Unleaded 87": 11.4,
            "Diesel": 9.8,
            "Electricity": 54
        }

        self.prices = {
            "Unleaded 87": 3.49,
            "Diesel": 3.89,
            "Electricity": 0.14
        }

        self.economy = {
            "Unleaded 87": 26.5,
            "Diesel": 32.0,
            "Electricity": 3.2
        }

        self.battery_voltage = 12.6
        self.engine_running = False
        # ==============================

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 14, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.035, anchor="center")

        tk.Label(root, text="FUEL & BATTERY STATUS", font=("Times New Roman", 30, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.09, anchor="center")

        # Fuel Type
        self.type_label = tk.Label(root, text="", font=("Times New Roman", 16, "bold"),
                                   fg="#c9a84c", bg="#07070c")
        self.type_label.place(relx=0.5, rely=0.145, anchor="center")

        # Current Fuel
        self.current_label = tk.Label(root, text="", font=("Times New Roman", 19, "bold"),
                                      fg="#00bfff", bg="#07070c")
        self.current_label.place(relx=0.5, rely=0.20, anchor="center")

        # Fuel Needed
        self.needed_label = tk.Label(root, text="", font=("Times New Roman", 18, "bold"),
                                     fg="#c9a84c", bg="#07070c")
        self.needed_label.place(relx=0.5, rely=0.25, anchor="center")

        # Percentage
        self.percent_label = tk.Label(root, text="", font=("Times New Roman", 14),
                                      fg="#8a9bb0", bg="#07070c")
        self.percent_label.place(relx=0.5, rely=0.295, anchor="center")

        # Bar
        self.bar_canvas = tk.Canvas(root, width=500, height=34, bg="#07070c", highlightthickness=0)
        self.bar_canvas.place(relx=0.5, rely=0.345, anchor="center")

        # Cost
        self.cost_label = tk.Label(root, text="", font=("Times New Roman", 15, "bold"),
                                   fg="#00bfff", bg="#07070c")
        self.cost_label.place(relx=0.5, rely=0.40, anchor="center")

        # Range
        self.range_label = tk.Label(root, text="", font=("Times New Roman", 17, "bold"),
                                    fg="#e8e6e3", bg="#07070c")
        self.range_label.place(relx=0.5, rely=0.46, anchor="center")

        # Fuel Economy
        self.economy_label = tk.Label(root, text="", font=("Times New Roman", 15),
                                      fg="#a89b6a", bg="#07070c")
        self.economy_label.place(relx=0.5, rely=0.51, anchor="center")

        # Engine Status
        self.engine_label = tk.Label(root, text="", font=("Times New Roman", 16, "bold"),
                                     fg="#e8e6e3", bg="#07070c")
        self.engine_label.place(relx=0.5, rely=0.57, anchor="center")

        # 12V Battery
        self.voltage_label = tk.Label(root, text="", font=("Times New Roman", 15, "bold"),
                                      fg="#a89b6a", bg="#07070c")
        self.voltage_label.place(relx=0.5, rely=0.62, anchor="center")

        # Battery Status
        self.batt_status_label = tk.Label(root, text="", font=("Times New Roman", 13),
                                          fg="#8a9bb0", bg="#07070c")
        self.batt_status_label.place(relx=0.5, rely=0.66, anchor="center")

        # Warning
        self.warning_label = tk.Label(root, text="", font=("Times New Roman", 13, "bold"),
                                      fg="#ff4444", bg="#07070c")
        self.warning_label.place(relx=0.5, rely=0.71, anchor="center")

        # Fuel Type Buttons
        btn_frame = tk.Frame(root, bg="#07070c")
        btn_frame.place(relx=0.5, rely=0.78, anchor="center")

        for text in ["Unleaded 87", "Diesel", "Electricity"]:
            tk.Button(btn_frame, text=text, font=("Times New Roman", 11),
                      bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=10, pady=4,
                      command=lambda t=text: self.change_type(t)).pack(side="left", padx=5)

        # Return
        tk.Button(root, text="  RETURN  ", font=("Times New Roman", 12, "bold"),
                  bg="#1a120a", fg="#c9a84c", relief="flat", padx=15, pady=5,
                  command=self.root.destroy).place(relx=0.5, rely=0.85, anchor="center")

        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 10), fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.93, anchor="center")

        self.canvas.bind("<Configure>", self.draw_decorations)
        self.update_display()

    def draw_seal(self, cx, cy, scale=0.75):
        gold = "#d4af37"
        dark_gold = "#9a7b2e"
        blue = "#00bfff"
        dark_blue = "#0f2a44"
        light = "#f0f0f0"
        s = scale

        # Wings
        left_wing = [
            cx - 18*s, cy - 6*s,
            cx - 55*s, cy - 35*s,
            cx - 110*s, cy - 42*s,
            cx - 140*s, cy - 28*s,
            cx - 125*s, cy - 8*s,
            cx - 85*s, cy + 4*s,
            cx - 45*s, cy + 12*s,
            cx - 18*s, cy + 6*s
        ]
        right_wing = [
            cx + 18*s, cy - 6*s,
            cx + 55*s, cy - 35*s,
            cx + 110*s, cy - 42*s,
            cx + 140*s, cy - 28*s,
            cx + 125*s, cy - 8*s,
            cx + 85*s, cy + 4*s,
            cx + 45*s, cy + 12*s,
            cx + 18*s, cy + 6*s
        ]
        self.decor.append(self.canvas.create_polygon(left_wing, fill=gold, outline=""))
        self.decor.append(self.canvas.create_polygon(right_wing, fill=gold, outline=""))

        # Seal circle
        r = 38 * s
        self.decor.append(self.canvas.create_oval(cx-r, cy-r, cx+r, cy+r, outline=gold, width=3))
        self.decor.append(self.canvas.create_oval(cx-r+6, cy-r+6, cx+r-6, cy+r-6, outline=blue, width=1))
        self.decor.append(self.canvas.create_oval(cx-r+11, cy-r+11, cx+r-11, cy+r-11, fill="#0a121c", outline=""))

        # Planet
        pr = 17 * s
        self.decor.append(self.canvas.create_oval(cx-pr, cy-pr, cx+pr, cy+pr, fill=dark_blue, outline=blue, width=2))
        self.decor.append(self.canvas.create_oval(cx-pr-7, cy-4, cx+pr+7, cy+4, outline="#8899aa", width=1))

        # Sword
        self.decor.append(self.canvas.create_line(cx, cy - 34*s, cx, cy + 32*s, fill=light, width=2))
        self.decor.append(self.canvas.create_line(cx - 12*s, cy - 13*s, cx + 12*s, cy - 13*s, fill=gold, width=3))
        self.decor.append(self.canvas.create_oval(cx-5*s, cy+26*s, cx+5*s, cy+36*s, fill=gold, outline=""))

        # Stars
        for dx, dy in [(-26, -26), (26, -26), (-27, 22), (27, 22)]:
            self.decor.append(self.canvas.create_text(cx + dx*s, cy + dy*s, text="★", fill=gold,
                                                      font=("Times New Roman", int(9*s), "bold")))

    def draw_decorations(self, event=None):
        for item in self.decor:
            self.canvas.delete(item)
        self.decor.clear()

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        m = 18

        # Lines
        self.decor.append(self.canvas.create_rectangle(m, 9, w-m, 13, fill="#c41e3a", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+40, 19, w-m-40, 23, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+80, 29, w-m-80, 33, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+80, h-33, w-m-80, h-29, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+40, h-23, w-m-40, h-19, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m, h-13, w-m, h-9, fill="#c41e3a", outline=""))

        # Smaller seals
        if w > 1100:
            seal_y = h // 2
            self.draw_seal(160, seal_y, scale=0.72)
            self.draw_seal(w - 160, seal_y, scale=0.72)

    def change_type(self, new_type):
        self.fuel_type = new_type
        self.update_display()

    def update_display(self):
        ftype = self.fuel_type
        current = self.current_fuel[ftype]
        maximum = self.max_fuel[ftype]
        price = self.prices[ftype]
        efficiency = self.economy[ftype]

        current = max(1, min(maximum, current + random.uniform(-0.25, 0.12)))
        self.current_fuel[ftype] = current

        percent = (current / maximum) * 100
        needed = maximum - current
        cost = needed * price

        if ftype == "Electricity":
            est_range = current * efficiency
            economy_text = f"Efficiency: {efficiency:.1f} mi/kWh"
            current_text = f"Current Charge: {current:.1f} kWh"
            needed_text = f"Energy Needed: {needed:.1f} kWh"
        else:
            est_range = current * efficiency
            economy_text = f"Fuel Economy: {efficiency:.1f} MPG"
            current_text = f"Current Fuel: {current:.1f} gallons"
            needed_text = f"Fuel Needed: {needed:.1f} gallons"

        if random.random() < 0.06:
            self.engine_running = not self.engine_running

        if self.engine_running:
            self.battery_voltage = round(random.uniform(13.7, 14.6), 2)
            engine_text = "Engine: ON"
            engine_color = "#00ff88"
            batt_status = "Charging"
        else:
            self.battery_voltage = round(random.uniform(12.1, 12.8), 2)
            engine_text = "Engine: OFF"
            engine_color = "#ff5555"
            batt_status = "Healthy" if self.battery_voltage >= 12.6 else "Fair" if self.battery_voltage >= 12.2 else "Weak"

        self.type_label.config(text=f"Fuel Type: {ftype}")
        self.current_label.config(text=current_text)
        self.needed_label.config(text=needed_text)
        self.percent_label.config(text=f"{percent:.0f}% Full")
        self.cost_label.config(text=f"Cost to Fill: ${cost:.2f}")
        self.range_label.config(text=f"Estimated Range: {est_range:.0f} miles")
        self.economy_label.config(text=economy_text)
        self.engine_label.config(text=engine_text, fg=engine_color)
        self.voltage_label.config(text=f"12V Battery: {self.battery_voltage:.2f} V")
        self.batt_status_label.config(text=f"Battery Status: {batt_status}")

        if percent <= 12:
            self.warning_label.config(text="⚠ CRITICAL FUEL LEVEL")
        elif self.battery_voltage < 12.1 and not self.engine_running:
            self.warning_label.config(text="⚠ LOW BATTERY VOLTAGE")
        else:
            self.warning_label.config(text="")

        # Bar
        self.bar_canvas.delete("all")
        bar_w = 460
        self.bar_canvas.create_rectangle(20, 4, 20+bar_w, 30, fill="#1a1a24", outline="#333")
        fill_w = int(bar_w * (percent / 100))
        color = "#00bfff" if percent > 50 else "#c9a84c" if percent > 25 else "#c41e3a"
        self.bar_canvas.create_rectangle(20, 4, 20+fill_w, 30, fill=color, outline="")
        self.bar_canvas.create_text(20+bar_w//2, 17, text=f"{percent:.0f}%", fill="white",
                                    font=("Times New Roman", 11, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = FuelScreen(root)
    root.mainloop()