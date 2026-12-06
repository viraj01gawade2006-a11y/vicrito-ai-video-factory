
import os
import random

LIBRARY = "assets/music_library"
AI_MUSIC = "assets/ai_generated"
PENDING = "output/pending_approval"

def select_music(mood="emotional"):
    os.makedirs(LIBRARY, exist_ok=True)
    os.makedirs(AI_MUSIC, exist_ok=True)
    os.makedirs(PENDING, exist_ok=True)

    available = []

    for folder, source in [
        (LIBRARY, "Free Library"),
        (AI_MUSIC, "AI Generated")
    ]:
        for filename in os.listdir(folder):
            if filename.lower().endswith((".mp3", ".wav")):
                available.append(
                    (os.path.join(folder, filename), source)
                )

    if not available:
        print("No music files found.")
        print("Add MP3/WAV files to the music folders first.")
        return None

    selected, source = random.choice(available)

    print("Mood:", mood)
    print("Music source:", source)
    print("Selected:", os.path.basename(selected))

    return selected

if __name__ == "__main__":
    select_music("emotional")

