import os
import sys

def run():
    with open("output/script.txt", "r") as f:
        script = f.read()

    os.makedirs("output/audio", exist_ok=True)
    audio_path = "output/audio/voice.mp3"

    # Method 1: gTTS (needs internet)
    try:
        from gtts import gTTS
        tts = gTTS(text=script, lang='en', slow=False)
        tts.save(audio_path)
        print("✅ Audio generated (gTTS)!")
        return
    except Exception as e:
        print(f"⚠️  gTTS failed: {e}")
        print("🔄 Trying offline method (pyttsx3)...")

    # Method 2: pyttsx3 (offline - no internet needed)
    try:
        import pyttsx3
        import tempfile
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)    # Speed
        engine.setProperty('volume', 1.0)  # Volume
        # Try to set English voice
        voices = engine.getProperty('voices')
        for voice in voices:
            if 'english' in voice.name.lower() or 'en' in voice.id.lower():
                engine.setProperty('voice', voice.id)
                break
        engine.save_to_file(script, audio_path)
        engine.runAndWait()
        print("✅ Audio generated (pyttsx3 offline)!")
        return
    except Exception as e:
        print(f"⚠️  pyttsx3 failed: {e}")
        print("📦 Install it: pip install pyttsx3")

    print("❌ Audio generation failed. Check internet or install pyttsx3.")
    sys.exit(1)

if __name__ == "__main__":
    run()