"""Build deck v2. Run from repo root: python -I slides/tools/build.py [first-last]"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deck2 as d
import notes2
import v2_new  # noqa: F401
import v2_p1  # noqa: F401
import v2_p4  # noqa: F401
import v2_p5  # noqa: F401
import v2_p6  # noqa: F401
import v2_p23  # noqa: F401
from notes2 import NOTES

KEEP = [1, 2, 3, 5, 6, 11, 12, 13, 16, 18, 19, 21, 22, 23, 25, 26, 27, 28, 29, 30, 35, 37, 38, 43, 44, 45, 47, 48, 49, 50, 51, 52, 53]
IDS = sorted(d.BUILDERS)
KEEP_IDS = [IDS[k - 1] for k in KEEP]
try:
    from notes3 import NOTES3
except ImportError:
    NOTES3 = {}
NOTES = {IDS[k - 1]: v for k, v in NOTES3.items()} if NOTES3 else {n: NOTES[n] for n in KEEP_IDS}


def notes_text(n):
    return NOTES[n]["text"] if n in NOTES else ""


def write_script_md():
    total = sum(v["secs"] for v in NOTES.values())
    lines = ["# Kịch bản thuyết trình bản 2 (rút gọn 33 slide)", "", f"Ước tính theo số từ ({notes2.SPEECH_RATE} từ/giây): **{total // 60}:{total % 60:02d}** cho các slide đã có lời nói.", ""]
    cur = None
    disp = {n: i + 1 for i, n in enumerate(KEEP_IDS)}
    for n in sorted(NOTES):
        part = d.PART_OF[n]
        if part != cur:
            cur = part
            sec, who = d.PARTS[part]
            tot = sum(NOTES[k]["secs"] for k in NOTES if d.PART_OF[k] == part)
            lines += [f"## {sec} · {who} (khoảng {tot // 60}:{tot % 60:02d})", ""]
        lines += [f"### Slide {disp[n]} · {NOTES[n]['title']} (≈ {NOTES[n]['secs']} giây)", ""]
        lines += [f"- {b}" for b in NOTES[n]["lines"]]
        lines.append("")
    with open(os.path.join(d.S, "SCRIPT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def write_slides_md():
    total = sum(v["secs"] for v in NOTES.values())
    lines = ["# Nội dung slide bản 2 (24/11/2026)", "",
             f"Sinh tự động từ `slides/tools/build.py`: {len(d.INDEX)} slide, ước tính {total // 60}:{total % 60:02d} nói kể cả video demo 3:01 (xem `SCRIPT.md`). Cách trình bày ở `DESIGN.md`.", "",
             "Quy tắc: trên slide không có đường dẫn file hay tên nội bộ; đường dẫn nguồn nằm ở cột cuối bảng này và trong Speaker Notes.", ""]
    cur = None
    for i, it in enumerate(d.INDEX, 1):
        if it["part"] != cur:
            cur = it["part"]
            sec, who = d.PARTS[cur]
            lines += ["", f"## {sec} · {who}", "", "| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |", "|---|---|---|---|"]
        secs = NOTES[it["id"]]["secs"] if it["id"] in NOTES else 0
        title = it["title"] or "(bìa)"
        lines.append(f"| {i} | {title} | {secs} | {'; '.join(it['src']) or ''} |".replace(" ", " "))
    with open(os.path.join(d.S, "SLIDES.md"), "w", encoding="utf-8") as f:
        f.write(chr(10).join(lines) + chr(10))


def main():
    only = None
    if len(sys.argv) > 1:
        a, b = sys.argv[1].split("-")
        only = range(int(a), int(b) + 1)
    sel = {n: fn for n, fn in d.BUILDERS.items() if n in KEEP_IDS and (only is None or n in only)}
    d.build(sel, notes_text)
    write_script_md()
    write_slides_md()


if __name__ == "__main__":
    main()
