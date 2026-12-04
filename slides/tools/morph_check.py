"""Frames of Morph transitions from the PowerPoint video: python -I slides/tools/morph_check.py <mp4> <out.png> <seconds-per-slide> <n-slides>
One row per transition: frames at +0.3, +0.55, +0.8, +1.1 s after the nominal slide change (PowerPoint video adds about 0.4 s)."""
import os
import subprocess
import sys
import tempfile

from PIL import Image

mp4, out, sec, n = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
w, h = 480, 270
sheet = Image.new("RGB", (w * 4, h * (n - 1)), (90, 90, 90))
tmp = tempfile.mkdtemp()
for k in range(1, n):
    for j, dt in enumerate((0.3, 0.55, 0.8, 1.1)):
        f = os.path.join(tmp, f"{k}_{j}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(k * sec + dt), "-i", mp4, "-frames:v", "1", f], check=False)
        if os.path.exists(f):
            sheet.paste(Image.open(f).convert("RGB").resize((w, h)), (j * w, (k - 1) * h))
sheet.save(out)
print("ok")
