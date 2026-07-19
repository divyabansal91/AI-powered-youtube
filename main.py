import os
import shutil
from step1_script import run as run_step1
from step2_audio import run as run_step2
from step3_video import run as run_step3
from step4_upload import run as run_step4

def clean_output():
    """Purane output files delete karo taaki fresh generate ho"""
    files_to_delete = [
        "output/script.txt",
        "output/audio/voice.mp3",
        "output/videos/final_video.mp4",
    ]
    for f in files_to_delete:
        if os.path.exists(f):
            os.remove(f)
            print(f"🗑️  Deleted old: {f}")
    
    # Purane frames bhi delete karo
    if os.path.exists("output/frames"):
        shutil.rmtree("output/frames")
        print("🗑️  Deleted old frames")
    
    print("✅ Old output cleared!\n")

def main():
    print("🚀 YouTube Automation Starting...")
    print("\n🧹 Cleaning old output...")
    clean_output()
    
    print("\n📝 Step 1: Generating Script...")
    run_step1()
    print("\n🎙️ Step 2: Generating Audio...")
    run_step2()
    print("\n🎬 Step 3: Creating Video...")
    run_step3()
    print("\n📤 Step 4: Checking Video...")
    run_step4()
    print("\n✅ All Done!")

if __name__ == "__main__":
    main()