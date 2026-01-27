import os
import requests

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

def generate_audio(script: str, voice_id: str, output_path):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    payload = {
        "text": script,
        "voice_settings": {
            "stability": 0.4,
            "similarity_boost": 0.7
        }
    }

    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }

    r = requests.post(url, json=payload, headers=headers)
    r.raise_for_status()

    with open(output_path, "wb") as f:
        f.write(r.content)
