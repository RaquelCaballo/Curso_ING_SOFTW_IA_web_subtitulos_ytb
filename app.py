from flask import Flask, render_template, request, jsonify
from yt_dlp import YoutubeDL
import tempfile
import os
import shutil
import re

app = Flask(__name__)


def fetch_subtitles_text(url):
    tmpdir = tempfile.mkdtemp(prefix="yt_subs_")
    try:
        ydl_opts = {
            'skip_download': True,
            'writeautomaticsub': True,
            'subtitlesformat': 'srt',
            'outtmpl': os.path.join(tmpdir, '%(id)s.%(ext)s'),
        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # find the srt file
        srt_file = None
        for name in os.listdir(tmpdir):
            if name.lower().endswith('.srt'):
                srt_file = os.path.join(tmpdir, name)
                break

        if not srt_file:
            return ''

        with open(srt_file, 'r', encoding='utf-8') as fh:
            lines = fh.read().splitlines()

        # remove sequence numbers and timestamp lines
        text_lines = []
        timestamp_re = re.compile(r'^\d{2}:\d{2}:\d{2},\d{3} -->')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.isdigit():
                continue
            if timestamp_re.match(line):
                continue
            text_lines.append(line)

        # join preserving line breaks
        return '\n'.join(text_lines)
    finally:
        try:
            shutil.rmtree(tmpdir)
        except Exception:
            pass


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/fetch', methods=['POST'])
def fetch():
    data = request.get_json() or {}
    url = data.get('url') or request.form.get('url')
    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    text = fetch_subtitles_text(url)
    return jsonify({'text': text})


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
