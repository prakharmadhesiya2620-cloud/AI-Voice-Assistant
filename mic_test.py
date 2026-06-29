import time
from pvrecorder import PvRecorder

try:
    # Initialize your default microphone at a standard 16kHz audio chunk frame
    recorder = PvRecorder(device_index=-1, frame_length=512)
    recorder.start()
    print("🎙️ Listening... Make some noise to test your mic levels! (Ctrl+C to stop)")
    
    while True:
        frame = recorder.read()
        # Calculate a crude volume amplitude level from the raw audio frame
        volume_level = sum(abs(sample) for sample in frame) // len(frame)
        print(f"Mic Level: {'█' * (volume_level // 50)}")
        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nStopping audio test stream.")
    recorder.stop()
    recorder.delete()