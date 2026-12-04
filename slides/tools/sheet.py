"""Contact sheet: python -I slides/tools/sheet.py <png_dir> <out_dir> <i0> <i1> ...  (2x2 per sheet, 1920x1080)
Takes file indices (as listed in dir order, 1-based) so partial decks work."""
import glob
import sys

from PIL import Image

d, out = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(f"{d}/slide-*.png"))
sel = [int(x) for x in sys.argv[3:]] or list(range(1, len(files) + 1))
for k in range(0, len(sel), 4):
    grp = sel[k:k + 4]
    sh = Image.new("RGB", (1920, 1080), (120, 120, 120))
    for i, n in enumerate(grp):
        im = Image.open(files[n - 1]).convert("RGB").resize((956, 538))
        sh.paste(im, ((i % 2) * 964, (i // 2) * 542))
    sh.save(f"{out}/sheet-{grp[0]:02d}.png")
print("ok", len(files))
