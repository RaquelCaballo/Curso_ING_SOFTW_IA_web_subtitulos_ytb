#!/usr/bin/env python3
import sys
from yt_dlp import YoutubeDL

url = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/watch?v=aAkMkVFwAoo"

ydl_opts = {
    'skip_download': True,
    'writeautomaticsub': True,
    'subtitlesformat': 'srt',
    'outtmpl': '%(id)s.%(ext)s',
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])
