"""Rasterize SVG icons to transparent 512px PNG with headless Edge (shapes need raster fills for animation).
Usage: python -I slides/tools/svg_to_png.py <svg_dir>
"""
import glob
import os
import subprocess
import sys
import tempfile

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
d = os.path.abspath(sys.argv[1])
for svg in sorted(glob.glob(os.path.join(d, "*.svg"))):
    png = svg[:-4] + ".png"
    html = os.path.join(tempfile.gettempdir(), "svg2png.html")
    with open(html, "w", encoding="utf-8") as f:
        f.write(f'<html><body style="margin:0;background:transparent"><img src="file:///{svg.replace(os.sep, "/")}" width="512" height="512"></body></html>')
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                    "--window-size=512,512", f"--screenshot={png}", "file:///" + html.replace(os.sep, "/")],
                   capture_output=True, check=False, timeout=60)
    print(os.path.basename(png), os.path.exists(png))
