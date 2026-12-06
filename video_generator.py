import subprocess
import asyncio
import edge_tts
import os

TEXT = "समुद्राच्या मध्यभागी एक जहाज सापडलं... पण त्यावर एकही माणूस नव्हता. जहाज व्यवस्थित होतं, जेवण तयार होतं, पण संपूर्ण crew गायब होता. आजही या रहस्याचं उत्तर मिळालेलं नाही."

async def create_video():
    os.makedirs("output", exist_ok=True)

    voice = edge_tts.Communicate(
        TEXT,
        "hi-IN-MadhurNeural"
    )
    await voice.save("output/voice.mp3")

    subprocess.run([
        "ffmpeg", "-y",
        "-f", "lavfi",
        "-i", "color=c=black:s=1080x1920:d=45",
        "-i", "output/voice.mp3",
        "-vf", "drawtext=text='THE MYSTERY':fontcolor=white:fontsize=65:x=(w-text_w)/2:y=h/2",
        "-map", "0:v",
        "-map", "1:a",
        "-shortest",
        "-t", "45",
        "-c:v", "libx264",
        "-c:a", "aac",
        "output/vicrito_video.mp4"
    ], check=True)

    print("Video created successfully!")

asyncio.run(create_video())
