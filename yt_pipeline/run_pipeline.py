import csv
import yaml
from pathlib import Path
from pipeline.utils import ensure_dir, save_text, save_json
from pipeline.llm import generate_script, generate_description
from pipeline.tts import generate_audio
from pipeline.image import generate_thumbnail
from pipeline.video import generate_video

# Load config
config = yaml.safe_load(open("inputs/channel_config.yaml"))

BASE_DIR = Path(config["output"]["base_dir"])
MODEL = config["llm"]["model"]

with open("inputs/prompts.csv") as f:
    reader = csv.DictReader(f)
    prompts = list(reader)

for row in prompts:
    video_id = row["video_id"]
    idea = row["idea"]

    video_dir = BASE_DIR / video_id
    ensure_dir(video_dir)

    print(f"▶ Processing {video_id}")

    script = generate_script(
        idea,
        MODEL,
        config["video_length_minutes"]
    )

    description = generate_description(script, MODEL)

    save_text(video_dir / "script.txt", script)
    save_text(video_dir / "description.txt", description)

    generate_audio(
        script,
        config["voice"]["voice_id"],
        video_dir / "audio.mp3"
    )

    generate_thumbnail(
        idea + " " + config["thumbnail"]["style"],
        video_dir / "thumbnail.png"
    )

    generate_video(
        video_dir / "audio.mp3",
        video_dir / "video.mp4"
    )

    save_json(video_dir / "metadata.json", {
        "video_id": video_id,
        "idea": idea,
        "status": "completed"
    })

    print(f"✅ {video_id} done\n")
