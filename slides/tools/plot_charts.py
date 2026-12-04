"""Draw the 3 slide charts in the deck palette (DESIGN.md).

Usage: python -I slides/tools/plot_charts.py <csv_dir> <out_dir>
Figure sizes equal the placement size on the slide (inches), so font sizes are real points.
"""
import csv
import sys
from datetime import datetime

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as md
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
BG, NAVY, BLUE, RED, SUB = "#F7F7F4", "#0F2742", "#0063B1", "#C4262E", "#586577"
GRID, TINT = "#E3E5E6", "#9AA3AE"  # navy tints
plt.rcParams.update({
    "font.family": "Segoe UI", "font.size": 14, "figure.facecolor": BG, "axes.facecolor": BG,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": TINT, "axes.labelcolor": SUB,
    "xtick.color": SUB, "ytick.color": SUB, "axes.titlecolor": NAVY,
})
thousands = lambda v, p=None: f"{int(v):,}"


def rd(p):
    with open(p, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["t"] = datetime.fromisoformat(r.get("m") or r.get("h"))
    return rows


# 1. incident 14/11 17:00-20:00 UTC (slide 2, full width 12.13 x 4.0 in)
r = [x for x in rd(f"{src}/incident.csv") if datetime(2019, 11, 14, 17) <= x["t"] < datetime(2019, 11, 14, 20)]
stop = datetime(2019, 11, 14, 18, 10)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(12.13, 3.3), sharex=True, gridspec_kw={"hspace": 0.5})
a1.plot([x["t"] for x in r], [int(x["views"]) for x in r], color=BLUE, lw=2.2)
a1.set_title("Lượt xem / phút", loc="left", fontsize=16, pad=4)
a1.set_ylim(0, 6000)
pre = [x for x in r if x["t"] <= stop]
post = [x for x in r if x["t"] >= stop]
a2.plot([x["t"] for x in pre], [int(x["purchases"]) for x in pre], color=BLUE, lw=2.2)
a2.plot([x["t"] for x in post], [int(x["purchases"]) for x in post], color=RED, lw=3.2)
a2.set_title("Đơn mua / phút", loc="left", fontsize=16, pad=4)
for a, vc in ((a1, TINT), (a2, RED)):
    a.axvline(stop, color=vc, ls="--", lw=1.4)
    a.yaxis.set_major_formatter(thousands)
    a.grid(axis="y", color=GRID)
    a.tick_params(labelsize=13)
a2.set_ylim(-8, 230)
a2.annotate("18:10 · không còn đơn mua nào", xy=(stop, 0), xytext=(datetime(2019, 11, 14, 18, 28), 120),
            color=RED, fontsize=18, fontweight="bold", arrowprops={"arrowstyle": "->", "color": RED, "lw": 1.6})
a2.xaxis.set_major_formatter(md.DateFormatter("%H:%M"))
a2.set_xlabel("Giờ UTC, 14/11/2019", fontsize=13)
fig.savefig(f"{out}/eda-incident-14-11.png", dpi=240, bbox_inches="tight", pad_inches=0.05)
plt.close(fig)

# 2. month hourly purchases (slide 9, 8.0 x 3.8 in)
r = rd(f"{src}/hourly.csv")
t = [x["t"] for x in r]
fig, a = plt.subplots(figsize=(8.0, 3.55))
a.plot(t, [int(x["purchases"]) for x in r], color=BLUE, lw=1.6)
pk = max(r, key=lambda x: int(x["purchases"]))
spans = [(datetime(2019, 11, 14, 18, 9), datetime(2019, 11, 16, 8, 32)),
         (datetime(2019, 11, 16, 15, 34), datetime(2019, 11, 17, 3, 43))]
for s_, e_ in spans:
    a.axvspan(s_, e_, color=RED, alpha=0.18, lw=0)
a.annotate("Sự cố: 0 đơn mua", xy=(datetime(2019, 11, 15, 12), 1500), xytext=(datetime(2019, 11, 6), 9500),
           color=RED, fontsize=16, fontweight="bold", ha="center", arrowprops={"arrowstyle": "->", "color": RED, "lw": 1.5})
a.annotate(f"Sale 17/11: {int(pk['purchases']):,} purchase/giờ", xy=(pk["t"], int(pk["purchases"])),
           xytext=(datetime(2019, 11, 18, 14), 12500), color=NAVY, fontsize=15, fontweight="bold", ha="left",
           arrowprops={"arrowstyle": "->", "color": NAVY, "lw": 1.3})
a.yaxis.set_major_formatter(thousands)
a.grid(axis="y", color=GRID)
a.set_title("Số purchase theo giờ, tháng 11/2019", loc="left", fontsize=15, pad=6)
a.xaxis.set_major_formatter(md.DateFormatter("%d/%m"))
a.xaxis.set_major_locator(md.DayLocator(interval=3))
a.tick_params(labelsize=13)
fig.savefig(f"{out}/eda-purchases-month.png", dpi=240, bbox_inches="tight", pad_inches=0.05)
plt.close(fig)

# 3. benchmark (slide 12, 8.0 x 4.0 in); source: docs/minh-report.md muc 1.3
labels = ["Laptop 1\nRyzen 9 · 32 luồng", "Laptop 2\ni7-11800H · 16 luồng", "Synapse serverless\n(japaneast)"]
vals = [0.56, 2.37, 86.6]
fig, a = plt.subplots(figsize=(8.0, 4.2))
bars = a.barh(labels[::-1], vals[::-1], color=[TINT, BLUE, BLUE], height=0.55)
for rect, v in zip(bars, vals[::-1]):
    a.text(rect.get_width() + 1.5, rect.get_y() + rect.get_height() / 2, f"{v} giây", va="center",
           fontsize=18, color=NAVY, fontweight="bold")
a.set_xlim(0, 112)
a.set_xticks([])
for s in ("left", "bottom"):
    a.spines[s].set_visible(False)
a.tick_params(axis="y", length=0, labelsize=14, labelcolor=NAVY)
fig.savefig(f"{out}/benchmark-laptop-synapse.png", dpi=240, bbox_inches="tight", pad_inches=0.05)
plt.close(fig)
for n in ("eda-incident-14-11", "eda-purchases-month", "benchmark-laptop-synapse"):
    w, h = Image.open(f"{out}/{n}.png").size
    print(n, round(w / h, 2))
