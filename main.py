import threading
from gui_dashboard import MarvinHUD
from voice_engine import start_listening

if __name__ == "__main__":
    print("[Initialization] Igniting Marvin Core Infrastructure...")
    
    # 1. Instantiate our graphical HUD display object
    hud = MarvinHUD()
    
    # 2. Bind the background voice listener routine onto an isolated, independent thread
    voice_thread = threading.Thread(target=start_listening, args=(hud,), daemon=True)
    voice_thread.start()
    
    # 3. Fire up our primary UI rendering sequence
    hud.mainloop()