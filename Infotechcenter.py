import tkinter as tk
from datetime import datetime
import urllib.request
import json
import threading

class WelcomeScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface")
        self.root.geometry("1400x850")
        self.root.configure(bg="#07070c")

        self.city = "New York"  # ← Change city here

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.decor_shapes = []

        # ===== Content =====
        self.header = tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 16, "bold"),
                               fg="#c9a84c", bg="#07070c")
        self.header.place(relx=0.5, rely=0.11, anchor="center")

        self.greeting_label = tk.Label(root, text="", font=("Times New Roman", 52, "bold"),
                                       fg="#e8e6e3", bg="#07070c")
        self.greeting_label.place(relx=0.5, rely=0.22, anchor="center")

        self.subtitle = tk.Label(root, text="Welcome back, Operative", font=("Times New Roman", 20),
                                 fg="#a89b6a", bg="#07070c")
        self.subtitle.place(relx=0.5, rely=0.31, anchor="center")

        self.time_label = tk.Label(root, text="", font=("Times New Roman", 17),
                                   fg="#6d7a8c", bg="#07070c")
        self.time_label.place(relx=0.5, rely=0.38, anchor="center")

        self.temp_label = tk.Label(root, text="Loading weather data...", font=("Times New Roman", 17),
                                   fg="#8a9bb0", bg="#07070c")
        self.temp_label.place(relx=0.5, rely=0.45, anchor="center")

        self.location_label = tk.Label(root, text="", font=("Times New Roman", 13),
                                       fg="#5a6a7a", bg="#07070c")
        self.location_label.place(relx=0.5, rely=0.50, anchor="center")

        self.warning_label = tk.Label(root, text="", font=("Times New Roman", 15, "bold"),
                                      fg="#ff4444", bg="#07070c")
        self.warning_label.place(relx=0.5, rely=0.56, anchor="center")

        self.seatbelt_label = tk.Label(root, text="SAFETY FIRST  •  BUCKLE YOUR SEATBELT",
                                       font=("Times New Roman", 16, "bold"), fg="#ffaa33", bg="#07070c")
        self.seatbelt_label.place(relx=0.5, rely=0.62, anchor="center")

        self.refresh_btn = tk.Button(root, text="  Refresh Weather  ", font=("Times New Roman", 12),
                                     bg="#1a1a24", fg="#8a9bb0", activebackground="#2a2a34",
                                     activeforeground="#c0d0e0", relief="flat", bd=0, padx=14, pady=6,
                                     cursor="hand2", command=self.refresh_weather)
        self.refresh_btn.place(relx=0.5, rely=0.70, anchor="center")

        self.engage_btn = tk.Button(root, text="  ENGAGE SYSTEMS  ", font=("Times New Roman", 15, "bold"),
                                    bg="#1a120a", fg="#c9a84c", activebackground="#2a1f12",
                                    activeforeground="#e8c96a", relief="flat", bd=0, padx=32, pady=11,
                                    cursor="hand2", command=self.on_engage)
        self.engage_btn.place(relx=0.5, rely=0.79, anchor="center")

        self.footer = tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                               font=("Times New Roman", 11), fg="#4a4535", bg="#07070c")
        self.footer.place(relx=0.5, rely=0.89, anchor="center")

        self.canvas.bind("<Configure>", self.on_resize)
        self.update_greeting()
        self.update_time()
        threading.Thread(target=self.fetch_weather, daemon=True).start()

    def draw_seal(self, cx, cy, scale=1.2):
        gold = "#d4af37"
        dark_gold = "#9a7b2e"
        blue = "#00bfff"
        dark_blue = "#0f2a44"
        light = "#f0f0f0"
        s = scale

        # ===== SHARP ANGULAR WINGS (UNSC style) =====
        # Left wing
        left_wing = [
            cx - 20*s, cy - 8*s,
            cx - 70*s, cy - 45*s,
            cx - 140*s, cy - 55*s,
            cx - 180*s, cy - 35*s,
            cx - 160*s, cy - 10*s,
            cx - 110*s, cy + 5*s,
            cx - 60*s, cy + 15*s,
            cx - 20*s, cy + 8*s
        ]
        # Left inner layer
        left_inner = [
            cx - 20*s, cy - 2*s,
            cx - 65*s, cy - 28*s,
            cx - 120*s, cy - 35*s,
            cx - 145*s, cy - 18*s,
            cx - 100*s, cy + 2*s,
            cx - 55*s, cy + 10*s,
            cx - 20*s, cy + 4*s
        ]

        # Right wing
        right_wing = [
            cx + 20*s, cy - 8*s,
            cx + 70*s, cy - 45*s,
            cx + 140*s, cy - 55*s,
            cx + 180*s, cy - 35*s,
            cx + 160*s, cy - 10*s,
            cx + 110*s, cy + 5*s,
            cx + 60*s, cy + 15*s,
            cx + 20*s, cy + 8*s
        ]
        # Right inner layer
        right_inner = [
            cx + 20*s, cy - 2*s,
            cx + 65*s, cy - 28*s,
            cx + 120*s, cy - 35*s,
            cx + 145*s, cy - 18*s,
            cx + 100*s, cy + 2*s,
            cx + 55*s, cy + 10*s,
            cx + 20*s, cy + 4*s
        ]

        self.decor_shapes.append(self.canvas.create_polygon(left_wing, fill=gold, outline=""))
        self.decor_shapes.append(self.canvas.create_polygon(right_wing, fill=gold, outline=""))
        self.decor_shapes.append(self.canvas.create_polygon(left_inner, fill=dark_gold, outline=""))
        self.decor_shapes.append(self.canvas.create_polygon(right_inner, fill=dark_gold, outline=""))

        # ===== SEAL RINGS =====
        r = 50 * s
        self.decor_shapes.append(self.canvas.create_oval(cx-r, cy-r, cx+r, cy+r, outline=gold, width=5))
        self.decor_shapes.append(self.canvas.create_oval(cx-r+8, cy-r+8, cx+r-8, cy+r-8, outline=blue, width=2))
        self.decor_shapes.append(self.canvas.create_oval(cx-r+14, cy-r+14, cx+r-14, cy+r-14, fill="#0a121c", outline=""))

        # ===== PLANET =====
        pr = 23 * s
        self.decor_shapes.append(self.canvas.create_oval(cx-pr, cy-pr, cx+pr, cy+pr, fill=dark_blue, outline=blue, width=2))
        self.decor_shapes.append(self.canvas.create_oval(cx-pr+6, cy-pr+4, cx-2, cy-2, fill="#1c4a75", outline=""))
        # Ring
        self.decor_shapes.append(self.canvas.create_oval(cx-pr-10, cy-5, cx+pr+10, cy+5, outline="#8899aa", width=2))

        # ===== SWORD =====
        self.decor_shapes.append(self.canvas.create_line(cx, cy - 46*s, cx, cy + 44*s, fill=light, width=3))
        self.decor_shapes.append(self.canvas.create_polygon(
            cx, cy - 52*s, cx-6*s, cy-40*s, cx+6*s, cy-40*s, fill=light, outline=""))
        self.decor_shapes.append(self.canvas.create_line(cx-17*s, cy-17*s, cx+17*s, cy-17*s, fill=gold, width=4))
        self.decor_shapes.append(self.canvas.create_rectangle(cx-3*s, cy+15*s, cx+3*s, cy+30*s, fill=dark_gold, outline=""))
        self.decor_shapes.append(self.canvas.create_oval(cx-6*s, cy+28*s, cx+6*s, cy+40*s, fill=gold, outline=""))

        # ===== STARS =====
        for dx, dy in [(-34, -34), (34, -34), (-36, 28), (36, 28)]:
            self.decor_shapes.append(self.canvas.create_text(
                cx + dx*s, cy + dy*s, text="★", fill=gold,
                font=("Times New Roman", int(12*s), "bold")))

    def draw_decorations(self, width, height):
        for shape in self.decor_shapes:
            self.canvas.delete(shape)
        self.decor_shapes.clear()

        red, gold, blue = "#c41e3a", "#c9a84c", "#00bfff"
        m = 18

        # Top lines
        self.decor_shapes.append(self.canvas.create_rectangle(m, 11, width-m, 16, fill=red, outline=""))
        self.decor_shapes.append(self.canvas.create_rectangle(m+45, 21, width-m-45, 26, fill=gold, outline=""))
        self.decor_shapes.append(self.canvas.create_rectangle(m+90, 31, width-m-90, 36, fill=blue, outline=""))

        # Bottom lines
        self.decor_shapes.append(self.canvas.create_rectangle(m+90, height-36, width-m-90, height-31, fill=blue, outline=""))
        self.decor_shapes.append(self.canvas.create_rectangle(m+45, height-26, width-m-45, height-21, fill=gold, outline=""))
        self.decor_shapes.append(self.canvas.create_rectangle(m, height-16, width-m, height-11, fill=red, outline=""))

        # Seals
        if width > 1150:
            seal_y = height // 2 + 5
            self.draw_seal(220, seal_y, scale=1.2)
            self.draw_seal(width - 220, seal_y, scale=1.2)

    def on_resize(self, event=None):
        self.draw_decorations(self.canvas.winfo_width(), self.canvas.winfo_height())

    def get_greeting(self):
        h = datetime.now().hour
        if 5 <= h < 12: return "GOOD MORNING"
        elif 12 <= h < 17: return "GOOD AFTERNOON"
        return "GOOD EVENING"

    def update_greeting(self):
        self.greeting_label.config(text=self.get_greeting())
        self.root.after(60000, self.update_greeting)

    def update_time(self):
        self.time_label.config(text=datetime.now().strftime("%A, %B %d  •  %I:%M %p"))
        self.root.after(1000, self.update_time)

    def weather_code_to_text(self, code):
        return {0:"Clear",1:"Mainly Clear",2:"Partly Cloudy",3:"Overcast",45:"Fog",48:"Icy Fog",
                51:"Light Drizzle",53:"Drizzle",55:"Heavy Drizzle",61:"Light Rain",63:"Rain",65:"Heavy Rain",
                71:"Light Snow",73:"Snow",75:"Heavy Snow",80:"Rain Showers",81:"Rain Showers",82:"Heavy Showers",
                95:"Thunderstorm",96:"Thunderstorm",99:"Severe Thunderstorm"}.get(code, "Unknown")

    def fetch_weather(self):
        try:
            self.root.after(0, lambda: self.temp_label.config(text="Updating weather..."))
            with urllib.request.urlopen(f"https://geocoding-api.open-meteo.com/v1/search?name={self.city.replace(' ','+')}&count=1", timeout=8) as r:
                geo = json.loads(r.read().decode())
            if "results" not in geo:
                self.root.after(0, lambda: self.temp_label.config(text="City not found"))
                return
            lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
            name, country = geo["results"][0]["name"], geo["results"][0].get("country","")
            with urllib.request.urlopen(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code&temperature_unit=fahrenheit", timeout=8) as r:
                data = json.loads(r.read().decode())
            temp = round(data["current"]["temperature_2m"])
            cond = self.weather_code_to_text(data["current"]["weather_code"])
            self.root.after(0, self.update_weather_ui, temp, cond, name, country)
        except Exception:
            self.root.after(0, lambda: self.temp_label.config(text="Unable to fetch weather"))

    def update_weather_ui(self, temp, condition, city, country):
        self.temp_label.config(text=f"Temperature: {temp}°F   |   Condition: {condition}")
        self.location_label.config(text=f"{city}, {country}")
        unsafe = ["Heavy Rain","Heavy Snow","Thunderstorm","Severe Thunderstorm","Heavy Showers"]
        self.warning_label.config(text="⚠ WARNING: UNSAFE WEATHER CONDITIONS DETECTED" if condition in unsafe or temp >= 95 or temp <= 28 else "")
        self.root.after(600000, lambda: threading.Thread(target=self.fetch_weather, daemon=True).start())

    def refresh_weather(self):
        threading.Thread(target=self.fetch_weather, daemon=True).start()

    def on_engage(self):
        print("Systems engaged → Proceeding to main interface...")

if __name__ == "__main__":
    root = tk.Tk()
    app = WelcomeScreen(root)
    root.mainloop()