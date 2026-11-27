"""Contact sheets of a video call, so the agent can see what was on screen and when: who presents (the tile names in
Meet, Zoom, Teams), which page or document is open, what is pointed at. Only ffmpeg is needed (any Python 3).

    python frames.py call.mp4 out_dir                 # a frame every 10 s, 4 x 4 per sheet
    python frames.py call.mp4 out_dir --every 5       # denser
    python frames.py call.mp4 out_dir --at 05:30 12:04  # full-size stills at these moments, to read small text

Sheets are named by the span they cover (sheet_00m00-02m40.jpg): frames run left to right, top to bottom, one every
--every seconds from the span's start. A recording without video gives nothing and says so.
"""
import argparse
import glob
import json
import os
import subprocess
import sys


def probe(media):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of", "json", media],
                       capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    video = any(s.get("codec_type") == "video" for s in d.get("streams", []))
    return video, float(d["format"]["duration"])


def mmss(t):
    return "%02dm%02d" % divmod(int(t), 60)


def seconds(s):
    parts = [float(p) for p in s.split(":")]
    t = 0.0
    for p in parts:
        t = t * 60 + p
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("media")
    ap.add_argument("out")
    ap.add_argument("--every", type=float, default=10.0, help="seconds between frames on a sheet")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--rows", type=int, default=4)
    ap.add_argument("--width", type=int, default=480, help="width of one frame on a sheet, px")
    ap.add_argument("--at", nargs="*", default=[], help="mm:ss moments for full-size stills")
    a = ap.parse_args()
    video, dur = probe(a.media)
    if not video:
        print("no video stream: an audio recording, nothing to show")
        return 0
    os.makedirs(a.out, exist_ok=True)
    if a.at:
        for at in a.at:
            t = seconds(at)
            path = os.path.join(a.out, "still_%s.jpg" % mmss(t))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", a.media, "-frames:v", "1", "-q:v", "2", path], check=True)
            print(path)
        return 0
    per = a.cols * a.rows
    tmp = os.path.join(a.out, "_sheet_%03d.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.media, "-vf",
                    "fps=1/%g,scale=%d:-2,tile=%dx%d" % (a.every, a.width, a.cols, a.rows), "-q:v", "4", tmp], check=True)
    for i, f in enumerate(sorted(glob.glob(os.path.join(a.out, "_sheet_*.jpg")))):
        start = i * per * a.every
        end = min(dur, (i + 1) * per * a.every)
        name = os.path.join(a.out, "sheet_%s-%s.jpg" % (mmss(start), mmss(end)))
        os.replace(f, name)
        print(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
