"""Cut the source screen recording into the storyboard's segments, for 16:9 and 9:16.

Usage: python3 -I build_footage.py <source.mp4> <out_dir>
Writes footage-16x9.mp4 (1920x1080) and footage-9x16.mp4 (1080x760 panel), 55.0 s each,
plus still-blur-16x9.png / still-blur-9x16.png for scene 2. No audio.
"""
import subprocess, sys, json
from pathlib import Path

SRC, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
WORK = OUT / "_seg"; WORK.mkdir(exist_ok=True)

# crops in source pixels (2560x1440): x, y, w, h
H = {  # 16:9
    "tbl":   (0, 180, 1280, 720),
    "dlgA":  (0, 380, 1480, 832),
    "rib":   (0, 0, 2000, 1125),
    "dlgN":  (0, 100, 1600, 900),
    "fmt":   (0, 0, 1600, 900),
    "tbl2":  (0, 250, 1240, 698),
}
V = {  # 9:16 panel 1080x760
    "tbl":   (0, 170, 1100, 774),
    "dlgA":  (320, 390, 1140, 802),
    "tblA":  (50, 420, 1100, 774),
    "menu":  (1000, 100, 1100, 774),
    "dlgN":  (520, 384, 1000, 704),
    "form":  (540, 200, 1000, 704),
    "pal":   (560, 0, 1000, 704),
    "tbl2":  (0, 250, 1100, 774),
}
STILL = None  # scene 2 (3-8 s) is a blurred still, inserted between seg 1 and seg 3

# (scene, src_in, src_out, speed, crop16, crop9)
SEGS = [
    ("s1",  116.0, 121.0, 5/3, "tbl",  "tbl"),
    STILL,
    ("s3a",  44.0,  50.0, 2.0, "dlgA", "dlgA"),
    ("s3b",  52.0,  54.0, 2.0, "dlgA", "tblA"),
    ("s3c",  65.0,  71.0, 2.0, "dlgA", "tblA"),
    ("s4a",  77.0,  80.5, 1.75, "rib", "tblA"),
    ("s4b",  80.5,  85.0, 1.5, "rib",  "menu"),
    ("s5",   86.0,  92.0, 1.0, "dlgN", "dlgN"),
    ("s6",   93.0, 104.0, 1.1, "dlgN", "form"),
    ("s7a", 108.0, 110.5, 1.0, "fmt",  "dlgN"),
    ("s7b", 110.5, 115.0, 1.0, "fmt",  "pal"),
    ("s7c", 115.0, 116.0, 1.0, "tbl",  "tbl"),
    ("s8a", 116.0, 121.0, 1.0, "tbl",  "tbl"),
    ("s8b", 121.2, 124.8, 1.0, "tbl",  "tbl"),
    ("s8c", 131.0, 135.8, 2.0, "tbl2", "tbl2"),
]
FMT = {"16x9": (H, 1920, 1080), "9x16": (V, 1080, 760)}
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
       "-g", "15", "-r", "30", "-an"]


def run(cmd):
    subprocess.run(cmd, check=True)


def frames(sec):
    return round(sec * 30)


report = {}
for fmt, (crops, W, Hh) in FMT.items():
    parts, t = [], 0.0
    for seg in SEGS:
        if seg is None:
            # scene 2: blurred still of the green table, 5 s
            x, y, w, h = crops["tbl"]
            png = OUT / f"still-blur-{fmt}.png"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "121.0", "-i", SRC, "-frames:v", "1",
                 "-vf", f"crop={w}:{h}:{x}:{y},scale={W}:{Hh}:flags=lanczos,gblur=sigma=18", str(png)])
            p = WORK / f"{fmt}-s2.mp4"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", str(png),
                 "-frames:v", str(frames(5.0)), *ENC, str(p)])
            parts.append(p); report.setdefault(fmt, []).append(("s2", t, t + 5.0)); t += 5.0
            continue
        name, a, b, sp, c16, c9 = seg
        x, y, w, h = crops[c16 if fmt == "16x9" else c9]
        dur = (b - a) / sp
        p = WORK / f"{fmt}-{name}.mp4"
        vf = (f"setpts=(PTS-STARTPTS)/{sp},crop={w}:{h}:{x}:{y},"
              f"scale={W}:{Hh}:flags=lanczos,fps=30")
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a}", "-to", f"{b}", "-i", SRC,
             "-vf", vf, "-frames:v", str(frames(dur)), *ENC, str(p)])
        parts.append(p); report.setdefault(fmt, []).append((name, round(t, 3), round(t + dur, 3)))
        t += dur
    lst = WORK / f"{fmt}.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    out = OUT / f"footage-{fmt}.mp4"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
         *ENC, "-movflags", "+faststart", str(out)])
    report[fmt + "_total"] = round(t, 3)

print(json.dumps(report, indent=1))
