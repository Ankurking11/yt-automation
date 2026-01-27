import subprocess

def generate_video(audio_path, output_path):
    """
    Example using a static background.
    Replace with Pictory / Runway / stock video stitching.
    """
    cmd = [
        "ffmpeg",
        "-loop", "1",
        "-i", "background.jpg",
        "-i", audio_path,
        "-c:a", "copy",
        "-c:v", "libx264",
        "-shortest",
        output_path
    ]

    subprocess.run(cmd, check=True)
