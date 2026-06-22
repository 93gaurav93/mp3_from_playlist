import os

import yt_dlp

OUTPUT_DIR = "result"


def _ydl_opts():
    return {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(OUTPUT_DIR, "%(title)s.%(ext)s"),
        "ignoreerrors": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "0",
            }
        ],
    }


def download(urls):
    """Download one or more video/playlist URLs as mp3 files into OUTPUT_DIR."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with yt_dlp.YoutubeDL(_ydl_opts()) as ydl:
        ydl.download(urls)


if __name__ == '__main__':
    print("Welcome to the Youtube Downloader")
    print("Please enter the type of content you want to download")
    print("1) Playlist")
    print("2) Single Video")

    choice = input("Enter your choice: ")
    if choice == "1":
        print("Please enter the playlist url")
        playlist_url = input()
        download([playlist_url])

    elif choice == "2":
        print("Please enter the video url")
        video_url = input()
        download([video_url])

    else:
        print("Please enter a valid option")

    print("Thank you for using the Youtube Downloader")
