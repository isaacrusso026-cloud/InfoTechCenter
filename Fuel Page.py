import tkinter as tk
import random

class FuelScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Fuel")
        self.root.geometry("1200x820")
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

        self.battery_voltage = 12.6
        self.engine_running = False
        # ==============================

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 14, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.04, anchor="center")

        tk.Label(root, text="FUEL & BATTERY STATUS", font=("Times New Roman", 32, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.10, anchor="center")

        # Fuel Type
        self.type_label = tk.Label(root, text="", font=("Times New Roman", 17, "bold"),
                                   fg="#c9a84c", bg="#07070c")
        self.type_label.place(relx=0.5, rely=0.165, anchor="center")

        # Current Fuel
        self.current_label = tk.Label(root, text="", font=("Times New Roman", 20, "bold"),
                                      fg="#00bfff", bg="#07070c")
        self.current_label.place(relx=0.5, rely=0.225, anchor="center")

        # Fuel Needed
        self.needed_label = tk.Label(root, text="", font=("Times New Roman", 19, "bold"),
                                     fg="#c9a84c", bg="#07070c")
        self.needed_label.place(relx=0.5, rely=0.28, anchor="center")

        # Percentage
        self.percent_label = tk.Label(root, text="", font=("Times New Roman", 15),
                                      fg="#8a9bb0", bg="#07070c")
        self.percent_label.place(relx=0.5, rely=0.33, anchor="center")

        # Bar
        self.bar_canvas = tk.Canvas(root, width=520, height=36, bg="#07070c", highlightthickness=0)
        self.bar_canvas.place(relx=0.5, rely=0.39, anchor="center")

        # Cost
        self.cost_label = tk.Label(root, text="", font=("Times New Roman", 16, "bold"),
                                   fg="#00bfff", bg="#07070c")
        self.cost_label.place(relx=0.5, rely=0.45, anchor="center")

        # Engine Status
        self.engine_label = tk.Label(root, text="", font=("Times New Roman", 18, "bold"),
                                     fg="#e8e6e3", bg="#07070c")
        self.engine_label.place(relx=0.5, rely=0.52, anchor="center")

        # 12V Battery
        self.voltage_label = tk.Label(root, text="", font=("Times New Roman", 17, "bold"),
                                      fg="#a89b6a", bg="#07070c")
        self.voltage_label.place(relx=0.5, rely=0.58, anchor="center")

        # Battery Status
        self.batt_status_label = tk.Label(root, text="", font=("Times New Roman", 14),
                                          fg="#8a9bb0", bg="#07070c")
        self.batt_status_label.place(relx=0.5, rely=0.63, anchor="center")

        # Warning
        self.warning_label = tk.Label(root, text="", font=("Times New Roman", 14, "bold"),
                                      fg="#ff4444", bg="#07070c")
        self.warning_label.place(relx=0.5, rely=0.69, anchor="center")

        # Fuel Type Buttons
        btn_frame = tk.Frame(root, bg="#07070c")
        btn_frame.place(relx=0.5, rely=0.77, anchor="center")

        for text in ["Unleaded 87", "Diesel", "Electricity"]:
            tk.Button(btn_frame, text=text, font=("Times New Roman", 11),
                      bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=11, pady=4,
                      command=lambda t=text: self.change_type(t)).pack(side="left", padx=6)

        # Return
        tk.Button(root, text="  RETURN  ", font=("Times New Roman", 12, "bold"),
                  bg="#1a120a", fg="#c9a84c", relief="flat", padx=16, pady=6,
                  command=self.root.destroy).place(relx=0.5, rely=0.85, anchor="center")

        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 10), fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.93, anchor="center")

        self.canvas.bind("<Configure>", self.draw_lines)
        self.update_display()

    def change_type(self, new_type):
        self.fuel_type = new_type
        self.update_display()

    def draw_lines(self, event=None):
        for item in self.decor:
            self.canvas.delete(item)
        self.decor.clear()
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        m = 18
        self.decor.append(self.canvas.create_rectangle(m, 10, w-m, 14, fill="#c41e3a", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+40, 20, w-m-40, 24, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+80, 30, w-m-80, 34, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+80, h-34, w-m-80, h-30, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+40, h-24, w-m-40, h-20, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m, h-14, w-m, h-10, fill="#c41e3a", outline=""))

    def update_display(self):
        ftype = self.fuel_type
        current = self.current_fuel[ftype]
        maximum = self.max_fuel[ftype]
        price = self.prices[ftype]

        # Simulate fuel change
        current = max(1, min(maximum, current + random.uniform(-0.25, 0.12)))
        self.current_fuel[ftype] = current

        percent = (current / maximum) * 100
        needed = maximum - current
        cost = needed * price

        # Engine & Battery simulation
        if random.random() < 0.07:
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
            if self.battery_voltage >= 12.6:
                batt_status = "Healthy"
            elif self.battery_voltage >= 12.2:
                batt_status = "Fair"
            else:
                batt_status = "Weak"

        if ftype == "Electricity":
            current_text = f"Current Charge: {current:.1f} kWh"
            needed_text = f"Energy Needed: {needed:.1f} kWh"
        else:
            current_text = f"Current Fuel: {current:.1f} gallons"
            needed_text = f"Fuel Needed: {needed:.1f} gallons"

        self.type_label.config(text=f"Fuel Type: {ftype}")
        self.current_label.config(text=current_text)
        self.needed_label.config(text=needed_text)
        self.percent_label.config(text=f"{percent:.0f}% Full")
        self.cost_label.config(text=f"Cost to Fill: ${cost:.2f}")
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
        bar_w = 480
        self.bar_canvas.create_rectangle(20, 4, 20+bar_w, 32, fill="#1a1a24", outline="#333")
        fill_w = int(bar_w * (percent / 100))
        color = "#00bfff" if percent > 50 else "#c9a84c" if percent > 25 else "#c41e3a"
        self.bar_canvas.create_rectangle(20, 4, 20+fill_w, 32, fill=color, outline="")
        self.bar_canvas.create_text(20+bar_w//2, 18, text=f"{percent:.0f}%", fill="white",
                                    font=("Times New Roman", 12, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = FuelScreen(root)
    root.mainloop()