import threading
import numpy as np
from pvrecorder import PvRecorder
import openwakeword
from openwakeword.model import Model
import pyttsx3
import speech_recognition as sr
import ollama

# Thread safety locks and state flags
is_processing = False
state_lock = threading.Lock()

def speak(text, hud_instance=None):
    """Converts text to speech by safely instantiating a localized COM runtime."""
    if hud_instance:
        hud_instance.after(0, lambda: hud_instance.update_log(f"Destiny: {text}"))
        
    # Crucial Fix: Initialize the TTS driver INSIDE the thread context executing the function
    try:
        local_engine = pyttsx3.init('sapi5')
        
        # --- ADD THESE LINES TO SWITCH TO FEMALE VOICE ---
        voices = local_engine.getProperty('voices')
        if len(voices) > 1:
            local_engine.setProperty('voice', voices[1].id) # Index 1 is typically Microsoft Zira (Female)
        # ------------------------------------------------
        
        local_engine.setProperty('rate', 175)
        local_engine.say(text)
        local_engine.runAndWait()
        
        # Cleanly delete the driver handle so the channel doesn't stay locked open
        del local_engine
    except Exception as e:
        print(f"[Audio Error] TTS runtime exception: {e}")

def listen_for_command(hud_instance=None):
    """Captures speech from the microphone and transcribes it into text strings."""
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = False
    recognizer.energy_threshold = 300 
    
    with sr.Microphone() as source:
        print("[Mic Array] Opening live stream listener...")
        if hud_instance:
            hud_instance.after(0, lambda: hud_instance.update_log("Listening for your command..."))
        
        try:
            audio_data = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            if hud_instance:
                hud_instance.after(0, lambda: hud_instance.update_log("Processing voice frequencies..."))
            
            spoken_text = recognizer.recognize_google(audio_data)
            print(f"[Mic Array] Transcribed command: {spoken_text}")
            if hud_instance:
                hud_instance.after(0, lambda: hud_instance.update_log(f"User: {spoken_text}"))
            return spoken_text
            
        except sr.WaitTimeoutError:
            print("[Mic Array] Silent timeout. No command detected.")
            return None
        except Exception as e:
            print(f"[Mic Array] Audio recognition error: {e}")
            return None

def process_ai_request(hud_instance):
    """Coordinates listening, offline Ollama inference, and text-to-speech feedback."""
    global is_processing
    try:
        command = listen_for_command(hud_instance)
        
        if not command:
            speak("I didn't catch that. Standing down.", hud_instance)
            return

        hud_instance.after(0, lambda: hud_instance.update_log("Consulting local neural arrays..."))
        
        # Local Ollama Inference Loop using llama3
        response = ollama.chat(
            model='llama3', 
            messages=[
                {
                    'role': 'system',
                    'content': 'You are DESTINY, a sophisticated, witty, and highly capable local AI assistant. Respond concisely in 1 or 2 sentences.'
                },
                {
                    'role': 'user',
                    'content': command
                }
            ]
        )
        
        ai_response = response['message']['content']
        
        if ai_response:
            speak(ai_response, hud_instance)
        else:
            speak("My local matrices returned an empty data array, sir.", hud_instance)
        
    except Exception as e:
        speak("I encountered an issue connecting to my local model engine.", hud_instance)
        print(f"\n[CRITICAL ERROR] Ollama execution failed: {e}\n")
        
    finally:
        with state_lock:
            is_processing = False

def start_listening(hud_instance):
    """Background loop checking streaming audio frames against wake-word models."""
    global is_processing
    
    print("[Core Engine] Initializing wake word files...")
    openwakeword.utils.download_models() 
    
    
    
    # Pass the relative file path directly inside the target list
    target_models = ["./Hey_Destiny_20260625_212347 (1).onnx"] 
    
    model = Model(
        wakeword_models=target_models, 
        inference_framework="onnx"
    )
    
    recorder = PvRecorder(device_index=-1, frame_length=1280)
    recorder.start()
    
    print("[Core Engine] Microphone array active. Listening for triggers: 'Hey Jarvis' or 'Marvin'...")
    
    while True:
        frame = recorder.read()
        
        if is_processing:
            continue
            
        audio_array = np.array(frame, dtype=np.int16)
        model.predict(audio_array)
        
        for model_name in model.prediction_buffer.keys():
            scores = list(model.prediction_buffer[model_name])
            
            if scores and scores[-1] > 0.5:
                with state_lock:
                    if is_processing:
                        break  
                    is_processing = True 
                
                # Update this check to match your custom model's file name
                if "Destiny" in model_name:
                    detected_name = "Hey Destiny"
                else:
                    detected_name = "Unknown Trigger"
                
                print(f"[Core Engine] Intercepted trigger: {detected_name}")
                model.reset()
                
                # Triggers the HUD display method safely on the main thread
                hud_instance.after(0, hud_instance.show_hud)
                speak("At your service. What do you require?", hud_instance)
                
                ai_thread = threading.Thread(target=process_ai_request, args=(hud_instance,), daemon=True)
                ai_thread.start()
                
                break