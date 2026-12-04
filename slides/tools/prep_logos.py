"""Product logos from Simple Icons (CC0 SVG; trademarks belong to their owners), tinted with brand colours, rasterized.
Download: https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/<name>.svg into slides/img/logos_svg/
Run from repo root: python -I slides/tools/prep_logos.py
"""
import os
import subprocess
import sys

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")
BRAND = {"powerbi": "F2C811", "grafana": "F46800", "telegram": "26A5E4", "terraform": "7B42BC", "github": "181717",
         "githubactions": "2088FF", "python": "3776AB", "kaggle": "20BEFF", "apachekafka": "231F20"}
out = os.path.join(S, "logos")
os.makedirs(out, exist_ok=True)
for name, hexv in BRAND.items():
    with open(os.path.join(S, "logos_svg", name + ".svg"), encoding="utf-8") as f:
        svg = f.read()
    svg = svg.replace("<path ", f'<path fill="#{hexv}" ')
    with open(os.path.join(out, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(svg)
subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg_to_png.py"), out], check=False)
