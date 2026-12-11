import tkinter as tk
import random

class FuelScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Fuel")
        self.root.geometry("1200x800")
        self.root.configure(bg="#07070c")

        # ========== SETTINGS ==========
        self.fuel_type = "Unleaded 87"     # Can be: "Unleaded 87", "Diesel", "Electricity"
        
        # Capacities
        self.max_fuel = {
            "Unleaded 87": 18.5,      # gallons
            "Diesel": 18.5,           # gallons
            "Electricity": 82         # kWh
        }
        
        self.current_fuel = {
            "Unleaded 87": 11.2,
            "Diesel": 9.8,
            "Electricity": 54
        }
        
        # Prices
        self.prices = {
            "Unleaded 87": 3.49,      # $ per gallon
            "Diesel": 3.89,           # $ per gallon
            "Electricity": 0.14       # $ per kWh
        }
        # ==============================

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 14, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.05, anchor="center")

        tk.Label(root, text="ENERGY STATUS", font=("Times New Roman", 36, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.12, anchor="center")

        # Fuel Type
        self.type_label = tk.Label(root, text="", font=("Times New Roman", 20, "bold"),
                                   fg="#c9a84c", bg="#07070c")
        self.type_label.place(relx=0.5, rely=0.20, anchor="center")

        # Current
        self.current_label = tk.Label(root, text="", font=("Times New Roman", 22, "bold"),
                                      fg="#00bfff", bg="#07070c")
        self.current_label.place(relx=0.5, rely=0.28, anchor="center")

        # Needed
        self.needed_label = tk.Label(root, text="", font=("Times New Roman", 22, "bold"),
                                     fg="#c9a84c", bg="#07070c")
        self.needed_label.place(relx=0.5, rely=0.35, anchor="center")

        # Percentage
        self.percent_label = tk.Label(root, text="", font=("Times New Roman", 17),
                                      fg="#8a9bb0", bg="#07070c")
        self.percent_label.place(relx=0.5, rely=0.42, anchor="center")

        # Bar
        self.bar_canvas = tk.Canvas(root, width=560, height=40, bg="#07070c", highlightthickness=0)
        self.bar_canvas.place(relx=0.5, rely=0.49, anchor="center")

        # Cost
        self.cost_label = tk.Label(root, text="", font=("Times New Roman", 18, "bold"),
                                   fg="#00bfff", bg="#07070c")
        self.cost_label.place(relx=0.5, rely=0.57, anchor="center")

        # Price
        self.price_label = tk.Label(root, text="", font=("Times New Roman", 14),
                                    fg="#a89b6a", bg="#07070c")
        self.price_label.place(relx=0.5, rely=0.63, anchor="center")

        # Warning
        self.warning_label = tk.Label(root, text="", font=("Times New Roman", 14, "bold"),
                                      fg="#ff4444", bg="#07070c")
        self.warning_label.place(relx=0.5, rely=0.69, anchor="center")

        # Fuel Type Buttons
        btn_frame = tk.Frame(root, bg="#07070c")
        btn_frame.place(relx=0.5, rely=0.77, anchor="center")

        tk.Button(btn_frame, text="Unleaded 87", font=("Times New Roman", 11),
                  bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=10, pady=4,
                  command=lambda: self.change_type("Unleaded 87")).pack(side="left", padx=6)

        tk.Button(btn_frame, text="Diesel", font=("Times New Roman", 11),
                  bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=10, pady=4,
                  command=lambda: self.change_type("Diesel")).pack(side="left", padx=6)

        tk.Button(btn_frame, text="Electricity", font=("Times New Roman", 11),
                  bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=10, pady=4,
                  command=lambda: self.change_type("Electricity")).pack(side="left", padx=6)

        # Return button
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

        # Small random change for demo
        current = max(1, min(maximum, current + random.uniform(-0.3, 0.15)))
        self.current_fuel[ftype] = current

        percent = (current / maximum) * 100
        needed = maximum - current
        cost = needed * price

        # Units
        if ftype == "Electricity":
            unit = "kWh"
            needed_text = f"Energy Needed: {needed:.1f} {unit}"
            current_text = f"Current Charge: {current:.1f} {unit}"
            price_text = f"Price: ${price:.2f} per kWh"
        else:
            unit = "gallons"
            needed_text = f"Gas Needed: {needed:.1f} {unit}"
            current_text = f"Current Fuel: {current:.1f} {unit}"
            price_text = f"Price: ${price:.2f} per gallon"

        self.type_label.config(text=f"Fuel Type: {ftype}")
        self.current_label.config(text=current_text)
        self.needed_label.config(text=needed_text)
        self.percent_label.config(text=f"{percent:.0f}% Full")
        self.cost_label.config(text=f"Cost to Fill: ${cost:.2f}")
        self.price_label.config(text=price_text)

        if percent <= 12:
            self.warning_label.config(text="⚠ CRITICAL LEVEL — RECHARGE/REFUEL IMMEDIATELY")
        elif percent <= 25:
            self.warning_label.config(text="⚠ LOW ENERGY WARNING")
        else:
            self.warning_label.config(text="")

        # Bar
        self.bar_canvas.delete("all")
        bar_w = 520
        self.bar_canvas.create_rectangle(20, 6, 20+bar_w, 34, fill="#1a1a24", outline="#333")
        fill_w = int(bar_w * (percent / 100))
        color = "#00bfff" if percent > 50 else "#c9a84c" if percent > 25 else "#c41e3a"
        self.bar_canvas.create_rectangle(20, 6, 20+fill_w, 34, fill=color, outline="")
        self.bar_canvas.create_text(20+bar_w//2, 20, text=f"{percent:.0f}%", fill="white",
                                    font=("Times New Roman", 12, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = FuelScreen(root)
    root.mainloop()