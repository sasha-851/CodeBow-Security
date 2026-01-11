import customtkinter as ctk
from PIL import Image
import os
import threading
import time
from tkinter import simpledialog

class AntivirusGUI(ctk.CTk):
    def __init__(self, core, reporter):
        super().__init__()

        # Основні налаштування
        self.core = core
        self.reporter = reporter
        self.title("CODEBOW SECURITY SYSTEM v1.0")
        self.geometry("1000x650")
        
        # Хакерська палітра
        ctk.set_appearance_mode("dark")
        self.neon_green = "#00FF41"
        self.dark_bg = "#050505"
        self.accent_blue = "#00F0FF" # для елементів як на другому щиті

        self.setup_ui()
        
        # Запуск фонового сканування
        threading.Thread(target=self.protection_loop, daemon=True).start()

    def setup_ui(self):
        # Конфігурація сітки
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ЛІВА ПАНЕЛЬ (Sidebar)
        self.sidebar = ctk.CTkFrame(self, width=250, fg_color="#0D0D0D", corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Додаємо ЛОГОТИП (з картинки)
        try:
            image_path = os.path.join(os.path.dirname(__file__), "logo.png")
            logo_image = ctk.CTkImage(light_image=Image.open(image_path),
                                     dark_image=Image.open(image_path),
                                     size=(180, 180))
            self.logo_label = ctk.CTkLabel(self.sidebar, image=logo_image, text="")
            self.logo_label.pack(pady=30)
        except:
            ctk.CTkLabel(self.sidebar, text="🛡️", font=("Arial", 80)).pack(pady=30)

        ctk.CTkLabel(self.sidebar, text="CODEBOW", font=("Courier New", 24, "bold"), 
                     text_color=self.neon_green).pack()
        ctk.CTkLabel(self.sidebar, text="SECURITY SYSTEM", font=("Courier New", 12), 
                     text_color=self.accent_blue).pack(pady=(0, 20))

        # КНОПКИ КЕРУВАННЯ
        self.btn_allow = ctk.CTkButton(self.sidebar, text="[ ALLOW PORT ]", 
                                       fg_color="transparent", border_width=1, 
                                       border_color=self.neon_green,
                                       text_color=self.neon_green,
                                       hover_color="#003311",
                                       font=("Courier New", 14, "bold"),
                                       command=self.handle_allow)
        self.btn_allow.pack(pady=10, padx=20, fill="x")

        # СТАТИСТИКА ВНИЗУ
        self.stat_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.stat_frame.pack(side="bottom", pady=30, padx=20, fill="x")
        
        self.stat_label = ctk.CTkLabel(self.stat_frame, text="STATUS: ACTIVE", 
                                       text_color=self.neon_green, font=("Courier New", 13))
        self.stat_label.pack()
        
        self.threat_count = ctk.CTkLabel(self.stat_frame, text="THREATS KILLED: 0", 
                                         text_color="white", font=("Courier New", 12))
        self.threat_count.pack()

        # ОСНОВНА ПАНЕЛЬ (Terminal View)
        self.main_container = ctk.CTkFrame(self, fg_color=self.dark_bg, corner_radius=15)
        self.main_container.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.terminal = ctk.CTkTextbox(self.main_container, fg_color="black", 
                                       text_color=self.neon_green,
                                       font=("Courier New", 14),
                                       border_width=1, border_color="#1A1A1A")
        self.terminal.pack(fill="both", expand=True, padx=15, pady=15)
        
        self.write_to_terminal(">> INITIALIZING CODEBOW CORE...")
        self.write_to_terminal(">> SECURITY PROTOCOLS LOADED.")
        self.write_to_terminal(">> MONITORING ACTIVE INTERFACES...")

    def write_to_terminal(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.terminal.insert("end", f"[{timestamp}] {message}\n")
        self.terminal.see("end")

    def handle_allow(self):
        port = simpledialog.askinteger("CODEBOW ACCESS", "Enter port to authorize:")
        if port and self.core.allow_port(port):
            self.write_to_terminal(f">> AUTHORIZED: Port {port} added to whitelist.")

    def protection_loop(self):
        while True:
            threats = self.core.get_active_threats()
            for t in threats:
                if self.core.kill_threat(t['pid']):
                    self.reporter.log_event(t['port'], t['name'])
                    self.after(0, lambda threat=t: self.update_threat_ui(threat))
            time.sleep(3)

    def update_threat_ui(self, threat):
        self.write_to_terminal(f"!! ALERT: BLOCKED {threat['name']} ON PORT {threat['port']}")
        self.threat_count.configure(text=f"THREATS KILLED: {self.core.stats['closed_today']}")