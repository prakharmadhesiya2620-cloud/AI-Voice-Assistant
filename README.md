# Destiny: Local AI Voice Assistant Engine

A modular, low-latency, completely local desktop voice assistant engine built in Python. This project orchestrates real-time acoustic frame processing, custom deep-learning wake word models, and asynchronous speech synthesis to interact seamlessly with local Large Language Models (LLMs).

---

## 🚀 Key Technical Features

* **Custom Wake Word Detection:** Integrated `openWakeWord` to process incoming acoustic streams locally against trained `.onnx` model graphs, explicitly tracking the custom trigger phrase **"Hey Destiny"**.
* **Low-Latency Audio Streaming:** Utilizes `PvRecorder` for efficient, real-time audio frame capture with precise chunk-size filtering.
* **Non-Blocking Speech Synthesis (TTS):** Implemented a decoupled multi-threaded `pyttsx3` architecture utilizing native Windows SAPI5 drivers configured with a clean female voice engine profile. This ensures audio playback does not block the core listening loop or UI performance.
* **Local LLM Integration:** Connected to highly efficient, locally executing open-source neural weights via `Ollama`.
* **Dynamic GUI Logging:** Features a custom Tkinter-based HUD interface that updates real-time operational logs asynchronously using safe thread scheduling (`.after()`).

---

## 🛠️ Project Structure

* `main.py` — The entry point initializing the graphical HUD workspace and system threads.
* `voice_engine.py` — Core audio loop handling microphone capture, ONNX model prediction, and the thread-safe `speak()` controller.
* `gui_dashboard.py` — Desktop interface tracking operational events, engine statuses, and session logs.
* `mic_test.py` — A diagnostic utility for configuring microphone levels and testing raw audio inputs.

---

## 📦 Installation & Setup

### 1. Clone the Workspace
```bash
git clone [https://github.com/prakharmadhesiya2620-cloud/AI-Voice-Assistant.git](https://github.com/prakharmadhesiya2620-cloud/AI-Voice-Assistant.git)
cd JarvisCore
