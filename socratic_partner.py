import os
import asyncio
import pygame
import edge_tts
import speech_recognition as sr
from groq import Groq

# --- CONFIGURATION ---
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
VOICE = "en-US-ChristopherNeural"
OUTPUT_FILE = "response.mp3"

SYSTEM_PROMPT = """
You are PaL. You are a Socratic Partner.
1. Listen to the user's idea.
2. Do NOT give the answer.
3. Ask ONE short, critical question to test their logic.
4. Be concise (max 2 sentences).
"""

# --- OPTIMIZED EARS (TURBO MODE) ---
r = sr.Recognizer()
r.pause_threshold = 0.5  # Wait only 0.5s of silence before processing (Standard is 0.8s)
r.dynamic_energy_threshold = False # Disable dynamic adjustment to prevent "drift"

# One-time calibration at startup (Saves 1s per turn)
print("...Calibrating background noise (Please be quiet)...")
with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source, duration=0.5)

def listen():
    with sr.Microphone() as source:
        print("\n[PaL is listening...] (Speak now)")
        try:
            # Fast listen with strict timeout
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("[Processing...]")
            text = r.recognize_google(audio)
            print(f"You said: '{text}'")
            return text
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            return None

# --- THE MOUTH ---
async def speak(text):
    print(f"\nPaL Says: {text}")
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(OUTPUT_FILE)
    
    pygame.mixer.init()
    pygame.mixer.music.load(OUTPUT_FILE)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

# --- THE BRAIN ---
def get_brain_response(user_input):
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

# --- MAIN LOOP ---
async def main():
    await speak("System Online. Turbo Mode Active. What is the plan?")
    
    while True:
        user_input = listen()
        if user_input:
            if any(word in user_input.lower() for word in ["exit", "quit", "stop"]):
                await speak("Shutting down.")
                break
            
            response = get_brain_response(user_input)
            await speak(response)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nExiting...")
