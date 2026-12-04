"""Prepare images for the deck: crops (mask personal info), recolored Fluent icons.
Run from repo root: python -I slides/tools/prep_images.py
"""
import glob
import os
import re

from PIL import Image, ImageDraw

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
S = os.path.join(R, "slides")
CROP = os.path.join(S, "img", "crop")
os.makedirs(CROP, exist_ok=True)


def crop(src, box, name, mask=(), fill=(255, 255, 255)):
    im = Image.open(os.path.join(R, src)).convert("RGB")
    d = ImageDraw.Draw(im)
    for m in mask:
        d.rectangle(m, fill=fill)
    im.crop(box).save(os.path.join(CROP, name), optimize=True)


crop("docs/img/tuan-realtime-web-1-truoc.jpg", (18, 100, 1068, 855), "realtime-before.png")
crop("docs/img/tuan-realtime-web-2-sau.jpg", (0, 98, 1050, 853), "realtime-after.png")
crop("docs/img/tuan-mobile-trang1-a.jpg", (0, 95, 870, 780), "mobile-kpi.png")
crop("docs/img/tuan-rls-shopee-trang1.jpg", (0, 0, 1231, 600), "rls-shopee.png")
crop("docs/img/tuan-trang3.jpg", (0, 45, 1306, 728), "trang3.png")
crop("docs/images/github-project.png", (360, 0, 1077, 655), "github-board.png")
crop("docs/images/github-ruleset.png", (30, 1230, 1130, 1575), "github-ruleset.png")
crop("slides/img/producer-terminal.png", (0, 40, 414, 424), "producer-terminal.png")
# ASA diagram: drop scrollbar (right) and zoom widget (left, paint white)
crop("slides/img/asa-job-diagram.png", (96, 0, 1556, 690), "asa-job-diagram.png", mask=[(50, 15, 110, 235)])
crop("docs/images/cost-by-service.png", (10, 670, 470, 972), "cost-donut.png")
# IAM: hide the email line under each name
iam_mask = [(70, y, 225, y + 15) for y in (64, 104, 224, 264, 304, 384, 464, 504, 544)] + [(76, 184, 222, 200)]
crop("docs/images/iam-rg.png", (0, 0, 856, 570), "iam-rg.png", mask=iam_mask)
# budget: alert table only (no spend numbers, no recipient email)
b = Image.open(os.path.join(R, "docs/images/budget.png")).convert("RGB")
b.crop((430, 690, 1010, 905)).save(os.path.join(CROP, "budget.png"), optimize=True)

crop("slides/img/telegram-alerts.png", (0, 55, 414, 654), "telegram.png")
crop("slides/img/grafana-war-room.png", (0, 42, 1500, 654), "grafana.png")
crop("docs/images/sql-free.png", (1090, 175, 1682, 345), "sql-free.png")

crop("docs/img/tuan-mobile-trang1-b.jpg", (20, 1275, 850, 1530), "nav-mobile.png")

# Fluent UI System Icons (MIT): recolor to the 3 deck colors
COLORS = {"navy": "0F2742", "blue": "0063B1", "white": "FFFFFF", "red": "C4262E"}
for f in glob.glob(os.path.join(S, "tools", "icons_src", "*.svg")):
    base = os.path.basename(f)[:-4]
    with open(f, encoding="utf-8") as fh:
        svg = fh.read()
    for cname, hexv in COLORS.items():
        out_svg = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="#{hexv}"', svg)
        with open(os.path.join(S, "img", "web", f"{base}-{cname}.svg"), "w", encoding="utf-8") as fh:
            fh.write(out_svg)
print("ok")
