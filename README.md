# Socratic Partner Agent (Centaur V1)

**A Hybrid Edge-Cloud AI that acts as a Thinking Partner.**

Unlike standard assistants (Siri/Alexa) that provide direct answers, this agent uses a **Socratic Logic Guardrail** to challenge your assumptions and force deep thinking. It runs on low-cost hardware (Chromebook/Pi) by offloading intelligence to the Groq LPU while keeping voice processing local.

---

## 🏗 Architecture (Hybrid-Edge)

* **Brain (Cloud):** Groq API (Llama 3.3 70B) for sub-300ms reasoning.
* **Mouth (Edge):** Edge TTS (Neural Voice) for zero-cost, natural speech.
* **Ears (Edge):** Google Speech Recognition for lightweight audio capture.
* **Logic (Local):** Python `asyncio` pipeline for real-time conversational flow.

## 🚀 Key Features

* **"Turbo Mode" Latency:** Optimized silence detection thresholds reduce turn-taking pauses to <0.5s.
* **Privacy-First:** Audio is processed in memory; no voice recordings are stored.
* **Hardware Agnostic:** Runs on ARM-based Chromebooks or Raspberry Pi 4/5.

---

## 🛠️ Setup & Installation

### 1. System Dependencies (Linux/Debian)
```bash
sudo apt-get update
sudo apt-get install -y portaudio19-dev python3-pyaudio build-essentialX

