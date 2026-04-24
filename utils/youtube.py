import yt_dlp
import os
import subprocess

def download_video(url):

    folder = "data/audio"

    if not os.path.exists(folder):
        os.makedirs(folder)

    # delete old files
    for file in os.listdir(folder):
        os.remove(os.path.join(folder, file))

    output = os.path.join(folder, "audio.%(ext)s")

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output,
        'noplaylist': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    # find downloaded file
    files = os.listdir(folder)

    input_file = os.path.join(folder, files[0])

    # convert to mp3
    mp3_file = os.path.join(folder, "audio.mp3")

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i",
        input_file,
        mp3_file
    ])

    return mp3_file