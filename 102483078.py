import os
import sys
from pytube import Search, YouTube
from pydub import AudioSegment


# ---------------- DOWNLOAD VIDEOS ---------------- #
import yt_dlp

def download_videos(n, singer):

    if not os.path.exists("Audios"):
        os.mkdir("Audios")

    print("\nDownloading audio directly...\n")

    search_query = f"ytsearch{n}:{singer} music videos"

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'Audios/audio%(playlist_index)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([search_query])


# ---------------- CONVERT + CUT AUDIO ---------------- #


# ---------------- MERGE MASHUP ---------------- #
from pydub import AudioSegment

def make_mashup(n, output):

    print("\nMerging mashup...\n")

    final_audio = AudioSegment.empty()

    for i in range(1, n+1):
        audio_path = f"Audios/audio{i}.mp3"
        clip = AudioSegment.from_mp3(audio_path)
        final_audio += clip

    final_audio.export(output, format="mp3")

    print(f"\nMashup created successfully: {output}")

# ---------------- MAIN ---------------- #
if __name__ == "__main__":

    # ---- Parameter Count Check ---- #
    if len(sys.argv) != 5:
        print("\nUsage:")
        print("python <file.py> <SingerName> <NumberOfVideos> <Duration> <OutputFile>\n")
        sys.exit(1)

    singer_name = sys.argv[1]

    # ---- Type Validation ---- #
    try:
        number_of_videos = int(sys.argv[2])
        duration = int(sys.argv[3])
    except ValueError:
        print("ERROR: Number of videos and duration must be integers.")
        sys.exit(1)

    output_file = sys.argv[4]

    # ---- Assignment Constraints ---- #
    if number_of_videos <= 10:
        print("ERROR: Number of videos must be greater than 10.")
        sys.exit(1)

    if duration <= 20:
        print("ERROR: Duration must be greater than 20 seconds.")
        sys.exit(1)

    # ---- Run Pipeline ---- #
    download_videos(number_of_videos, singer_name)
    make_mashup(number_of_videos, output_file)
