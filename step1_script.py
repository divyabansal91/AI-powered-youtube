import os
import random
from datetime import date, datetime

TOPICS = [
    ("GPT-5 Just Broke Every AI Record!", "OpenAI's GPT-5 has achieved something impossible...", "GPT-5 can solve PhD-level problems in seconds and scored 95% on medical exams - higher than most doctors!"),
    ("This Robot Can Now Feel Pain!", "What if robots could feel pain just like humans?", "MIT created artificial skin that detects pressure and heat - robots can now protect themselves like humans!"),
    ("AI Discovered 2 Million New Species!", "Scientists found more species in 6 months than humans found in 200 years...", "AI analyzed DNA from soil and water worldwide, identifying 2 million unknown species completely changing biology!"),
    ("Neuralink Changed Everything!", "A paralyzed man just controlled a computer with thoughts alone...", "Neuralink's brain chip allowed a paralyzed patient to browse internet and play games using only his mind!"),
    ("NASA Found Life on Europa!", "Jupiter's moon may harbor alien life beneath its icy surface...", "NASA detected complex organic molecules suggesting microbial life exists in Europa's underground ocean!"),
    ("AI Can Clone Your Voice in 3 Seconds!", "Your voice can be perfectly cloned from just 3 seconds of audio...", "New AI models replicate any voice with 99% accuracy - raising serious security questions worldwide!"),
    ("World's First AI Doctor Performs Surgery!", "An AI just performed surgery better than any human surgeon...", "The AI surgical system completed a 6-hour heart surgery with zero errors - now in 15 countries!"),
    ("Quantum Computer Solves 10,000 Year Problem!", "Google's quantum computer just did the impossible...", "A 10,000-year calculation solved in 4 minutes - this will transform medicine and climate science forever!"),
    ("AI Writing 90% of Code by 2026!", "Software engineers are being replaced faster than anyone predicted...", "GitHub Copilot now generates 46% of all new code - Google and Meta report AI writes 25% of their codebase!"),
    ("China's AI Reads Your Mind!", "China's new AI predicts what you think before you say it...", "Neural interface decodes brain signals with 94% accuracy - revolutionizing communication for disabled people!"),
    ("This AI Predicted Earthquake 3 Days Early!", "For the first time ever, AI predicted a major earthquake before it happened...", "Google DeepMind's AI model predicted a 7.2 magnitude earthquake 72 hours before it struck - saving thousands!"),
    ("Robot That Learns Like a Baby!", "This robot learned to walk, talk, and cook just by watching humans for one week...", "Figure AI's humanoid robot learned complex tasks through observation alone - no programming required!"),
]

def run():
    # Har run pe alag topic — time based seed
    random.seed(datetime.now().microsecond)
    topic = random.choice(TOPICS)
    
    title, hook, content = topic
    
    script = f"""Title: {title}

Hook: {hook}

Main Content:
{content}

Call to Action:
If this blew your mind, smash that like button and subscribe for daily AI facts! Comment below which fact shocked you most!"""

    os.makedirs("output", exist_ok=True)
    with open("output/script.txt", "w") as f:
        f.write(script)
    print("✅ Script generated!")
    print(f"📌 Today's topic: {title}")
    return script

if __name__ == "__main__":
    run()