import customtkinter as ctk
import psutil

# Set dark sci-fi theme colors
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class DestinyHUD(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window settings for an integrated look
        self.title("DESTINY INTERFACE")
        self.geometry("950x550+200+100") # This places the window at a specific coordinate
        self.attributes("-alpha", 0.92)       # Sleek transparent aesthetic
        self.overrideredirect(False)           # Removes standard window borders
        self.resizable(False, False)
        
        # Create a 2x2 layout grid
        self.grid_columnconfigure((0, 1), weight=1, pad=15)
        self.grid_rowconfigure((0, 1), weight=1, pad=15)
        
        # 1. Voice Status Box (Top-Left)
        self.hub_frame = ctk.CTkFrame(self, corner_radius=15, border_width=2, border_color="#00d2ff")
        self.hub_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        self.hub_title = ctk.CTkLabel(self.hub_frame, text="⚡ DESTINY MAIN CORE", font=("Courier New", 22, "bold"), text_color="#00d2ff")
        self.hub_title.pack(pady=20)
        self.status_text = ctk.CTkLabel(self.hub_frame, text="STATUS: DORMANT", font=("Consolas", 16), text_color="#aaaaaa")
        self.status_text.pack(expand=True)

        # 2. Hardware Telemetry Box (Top-Right)
        self.sys_frame = ctk.CTkFrame(self, corner_radius=15)
        self.sys_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        self.cpu_metric = ctk.CTkLabel(self.sys_frame, text="SYSTEM STATUS\n\nCPU LOAD: 0%\nRAM USAGE: 0%", font=("Consolas", 16, "bold"))
        self.cpu_metric.pack(expand=True)
        
        # 3. Automation Controls (Bottom-Left)
        self.control_frame = ctk.CTkFrame(self, corner_radius=15)
        self.control_frame.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")
        self.close_btn = ctk.CTkButton(self.control_frame, text="DISMISS HUD", fg_color="#ff3b30", hover_color="#c72c24", command=self.hide_hud)
        self.close_btn.pack(expand=True)

        # 4. Terminal Log Stream (Bottom-Right)
        self.log_frame = ctk.CTkFrame(self, corner_radius=15, fg_color="#090d16")
        self.log_frame.grid(row=1, column=1, padx=15, pady=15, sticky="nsew")
        self.log_stream = ctk.CTkLabel(self.log_frame, text="[SYSTEM LOGS]\nInitialize background audio arrays...", text_color="#00ff66", font=("Consolas", 12), justify="left", anchor="nw")
        self.log_stream.pack(padx=15, pady=15, fill="both", expand=True)

        # Keep the window entirely hidden initially
        self.withdraw()
        
        # Start real-time hardware telemetry updates
        self.refresh_telemetry()

    def show_hud(self):
        """Triggers instantly when called by the voice listener thread."""
        self.deiconify()
        self.attributes("-topmost", True)  # Forces window to the absolute front
        self.status_text.configure(text="STATUS: LISTENING...", text_color="#00ff66")
        self.update_log("Wake word intercepted. Awaken protocols initiated.")

    def hide_hud(self):
        """Minimizes the interface seamlessly back to background mode."""
        self.withdraw()

    def update_log(self, incoming_text):
        """Pipes real-time text updates directly onto the screen layout."""
        self.log_stream.configure(text=f"[SYSTEM LOGS]\n-> {incoming_text}")

    def refresh_telemetry(self):
        """Background loop updating system telemetry data dynamically."""
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        self.cpu_metric.configure(text=f"SYSTEM STATUS\n\nCPU LOAD: {cpu}%\nRAM USAGE: {ram}%")
        self.after(1000, self.refresh_telemetry)