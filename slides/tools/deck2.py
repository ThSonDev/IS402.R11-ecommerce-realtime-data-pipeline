"""Library for deck v2: tokens, grid, helpers, build + export plumbing (officecli batch).

Slides live in v2_*.py modules that register builder functions in BUILDERS; build.py imports them and runs main().
Output: slides/IS402-R11-megasale.pptx, slides/SCRIPT.md
"""
import json
import os
import re
import subprocess

from PIL import Image
from src_map import SRC_MAP

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
S = os.path.join(R, "slides")
OUT = os.path.join(S, "IS402-R11-megasale.pptx")

# ---------------------------------------------------------------- tokens
BG, NAVY, BLUE, RED, SUB = "F7F7F4", "0F2742", "0063B1", "C4262E", "586577"


def mix(c, pct, base=BG):
    a, b = [[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in (c, base)]
    return "".join(f"{round(x * pct + y * (1 - pct)):02X}" for x, y in zip(a, b))


TINT, TINT_B, TINT_R = mix(NAVY, 0.06), mix(BLUE, 0.08), mix(RED, 0.08)
LINE, LINE_D = mix(NAVY, 0.14), mix(NAVY, 0.30)
LIGHT_B = "9CC4EA"     # tint of the blue, for code keywords on navy (contrast 8:1)
LIGHT_N = "A7B2C0"     # tint of navy, for comments on navy
NB = " "
F, FS, FM = "Segoe UI", "Segoe UI Semibold", "Consolas"

W, H, M = 960.0, 540.0, 43.2
CW = W - 2 * M
GUT = 18.0
COLW = (CW - 11 * GUT) / 12
TITLE_Y, TITLE_H = M, 80.0
EV_Y = TITLE_Y + TITLE_H + 24
FOOT_Y = H - M - 16
EV_B = FOOT_Y - 16
G = 16.0

PARTS = {1: ("Phần 1 · Mở đầu", "Sơn"), 2: ("Phần 2 · Dữ liệu và Kafka", "Minh"), 3: ("Phần 3 · Xử lý luồng và lưu trữ", "Thắng"),
         4: ("Phần 4 · Vận hành: Grafana và Telegram", "Sơn"), 5: ("Phần 5 · Power BI", "Tuấn"), 6: ("Phần 6 · Hạ tầng, chi phí và kết", "Sơn")}


class _PartOf:
    """slide id (int, or float for slides inserted between two ids) -> part number"""

    def __getitem__(self, n):
        for limit, part in ((12.99, 1), (17.99, 2), (25.99, 3), (32.99, 4), (40.99, 5)):
            if n <= limit:
                return part
        return 6


PART_OF = _PartOf()
# slides whose source line gets "Bảng n." (tables) or "Hình n." (pictures, charts drawn from shapes) numbering
TABLE_IDS = {12, 17.3, 20, 22, 26, 43.5}
FIG_IDS = {11, 16, 17, 17.6, 24, 24.6, 33, 41}


def cx(c):
    return M + c * (COLW + GUT)


def cw(n):
    return n * COLW + (n - 1) * GUT


# ---------------------------------------------------------------- batch builder
CMDS = []
BUILDERS = {}
INDEX = []
_state = {"slide": 0, "n": 0, "title": None, "transition": None, "idx": 0}


def builder(n):
    def deco(fn):
        BUILDERS[n] = fn
        return fn
    return deco


def emit(**kw):
    CMDS.append(kw)


def pt(v):
    return f"{v:.2f}pt"


def new_name(p="s"):
    _state["n"] += 1
    return f"{p}{_state['n']}"


def sl():
    return f"/slide[{_state['idx']}]"


TOK = re.compile(r"(\*\*.+?\*\*|\{\{\w+\|.+?\}\})")


def parse(text, base):
    """markup: **semibold**, {{red|x}} {{blue|x}} {{sub|x}} {{white|x}} {{mono|x}} {{kw|x}} {{cm|x}} {{s28|x}}"""
    runs = []
    for part in TOK.split(text):
        if not part:
            continue
        st = dict(base)
        if part.startswith("**"):
            part = part[2:-2]
            st["font"] = FS
        elif part.startswith("{{"):
            tag, part = part[2:-2].split("|", 1)
            if tag == "red":
                st.update(color=RED, font=FS)
            elif tag == "blue":
                st.update(color=BLUE, font=FS)
            elif tag == "sub":
                st.update(color=SUB)
            elif tag == "white":
                st.update(color="FFFFFF", font=FS)
            elif tag == "mono":
                st.update(font=FM)
            elif tag == "kw":
                st.update(color=LIGHT_B)
            elif tag == "cm":
                st.update(color=LIGHT_N)
            elif tag == "lr":
                st.update(color="F2B8BB")
            elif re.fullmatch(r"s\d+", tag):
                st.update(size=int(tag[1:]), color=SUB, font=F, bold=False)
        runs.append((part, st))
    return runs


def rprops(txt, st):
    p = {"text": txt, "font": st["font"], "size": str(st["size"]), "color": st["color"]}
    if st.get("bold"):
        p["bold"] = "true"
    return p


def T(x, y, w, h, paras, size=20, color=NAVY, font=F, align="l", valign="t", line=1.0, before=0,
      fill=None, bold=False, geom=None, adj=None, name=None, lc=None):
    """text box. paras: str | list[str | dict(text=..., size=..., color=..., font=..., align=..., before=...)]"""
    if isinstance(paras, str):
        paras = [paras]
    name = name or new_name("t")
    if size == 12 and isinstance(paras[0], str) and paras[0] in SRC_MAP:
        _state.setdefault("srcorig", []).append(paras[0])
        paras = [SRC_MAP[paras[0]]] + list(paras[1:])
    if size == 12 and color == SUB and align == "l" and abs(x - M) <= 40 and y < FOOT_Y and isinstance(paras[0], str) and not paras[0].startswith(("Hình", "Bảng")):
        if _state.get("has_img"):
            _state["fig"] = _state.get("fig", 0) + 1
            paras = [f"Hình {_state['fig']}. " + paras[0]] + list(paras[1:])
        elif _state.get("has_tab"):
            _state["tab"] = _state.get("tab", 0) + 1
            paras = [f"Bảng {_state['tab']}. " + paras[0]] + list(paras[1:])
    base = {"size": size, "color": color, "font": font, "bold": bold}
    path = f"{sl()}/shape[@name={name}]"
    for i, p in enumerate(paras):
        ps = dict(base)
        pal, pbef = align, before
        if isinstance(p, dict):
            ps.update({k: v for k, v in p.items() if k in ("size", "color", "font", "bold")})
            pal = p.get("align", align)
            pbef = p.get("before", before)
            txt = p["text"]
        else:
            txt = p
        runs = parse(txt, ps)
        first = runs[0]
        al = {"l": "left", "c": "center", "r": "right"}[pal]
        if i == 0:
            props = {"name": name, "x": pt(x), "y": pt(y), "width": pt(w), "height": pt(h), "margin": "0",
                     "valign": {"t": "top", "m": "middle", "b": "bottom"}[valign], "autoFit": "none",
                     "fill": fill or "none", "line": "none", "align": al, "lineSpacing": f"{line}x"}
            props.update(rprops(first[0], first[1]))
            if geom:
                props["geometry"] = geom
            if adj:
                props["adj"] = adj
            if lc:
                props["margin"] = f"{lc}pt"
            emit(command="add", parent=sl(), type="shape", props=props)
        else:
            props = rprops(first[0], first[1])
            props.update(align=al, spaceBefore=pt(pbef), lineSpacing=f"{line}x")
            emit(command="add", parent=path, type="paragraph", props=props)
        for rt, rs in runs[1:]:
            emit(command="add", parent=f"{path}/paragraph[{i + 1}]", type="run", props=rprops(rt, rs))
    return name


def B(x, y, w, h, fill=None, line=None, lw=1.0, r=0.0, name=None, geom=None):
    props = {"name": name or new_name("b"), "x": pt(x), "y": pt(y), "width": pt(w), "height": pt(h),
             "fill": fill or "none", "line": line or "none"}
    if line:
        props["lineWidth"] = pt(lw)
    if geom:
        props["geometry"] = geom
    elif r:
        props["geometry"] = "roundRect"
        props["adj"] = f"adj:val {min(50000, int(r / min(w, h) * 100000))}"
    emit(command="add", parent=sl(), type="shape", props=props)
    return props["name"]


def HL(x, y, w, color=LINE, wt=1.5):
    B(x, y, w, wt, fill=color)


def VL(x, y, h, color=LINE, wt=1.5):
    B(x, y, wt, h, fill=color)


def ARROW(x1, y1, x2, y2, color=SUB, wt=2.25, name=None):
    emit(command="add", parent=sl(), type="connector",
         props={"x": pt(min(x1, x2)), "y": pt(min(y1, y2)), "width": pt(abs(x2 - x1)), "height": pt(abs(y2 - y1)),
                "color": color, "lineWidth": pt(wt), "tailEnd": "triangle", "name": name or new_name("a")})


def HARROW(x1, yc, x2, color=SUB, name=None, h=18):
    """horizontal block arrow (a shape, so it can be animated)."""
    return B(x1, yc - h / 2, x2 - x1, h, fill=color, geom="rightArrow", name=name)


def img_size(path):
    with Image.open(path) as im:
        return im.size


def IMG(*parts):
    return os.path.join(S, "img", *parts)


def DOC(*parts):
    return os.path.join(R, "docs", *parts)


def P(path, x, y, w, h, alt, align="l", valign="t", frame=True, white=False, name=None):
    """picture fitted (no crop, no distortion) in box; returns placed (x, y, w, h)."""
    iw, ih = img_size(path)
    k = min(w / iw, h / ih)
    pw, ph = iw * k, ih * k
    px = x + {"l": 0, "c": (w - pw) / 2, "r": w - pw}[align]
    py = y + {"t": 0, "m": (h - ph) / 2, "b": h - ph}[valign]
    if white:
        B(px, py, pw, ph, fill="FFFFFF")
    _state["has_img"] = True
    props = {"src": path.replace("\\", "/"), "x": pt(px), "y": pt(py), "width": pt(pw), "height": pt(ph), "alt": alt}
    if name:
        props["name"] = name
    emit(command="add", parent=sl(), type="picture", props=props)
    if frame:
        B(px, py, pw, ph, line=LINE_D, lw=1.5)
    return px, py, pw, ph


def IC(path, x, y, s, name=None, alt=""):
    """icon as a shape with picture fill (so it can be animated). path = png."""
    name = name or new_name("ic")
    emit(command="add", parent=sl(), type="shape",
         props={"name": name, "x": pt(x), "y": pt(y), "width": pt(s), "height": pt(s), "image": path.replace("\\", "/"),
                "line": "none", "alt": alt})
    return name


def AZ(name, x, y, s, shape_name=None):
    return IC(IMG("azure", name + ".png"), x, y, s, shape_name, name)


def LG(name, x, y, s, shape_name=None):
    return IC(IMG("logos", name + ".png"), x, y, s, shape_name, name)


def FL(name, color, x, y, s, shape_name=None):
    """Fluent icon (svg picture; not animatable on its own)."""
    emit(command="add", parent=sl(), type="picture",
         props={"src": IMG("web", f"{name}-{color}.svg").replace("\\", "/"), "x": pt(x), "y": pt(y), "width": pt(s), "height": pt(s), "alt": name})


def reveal(*names, first="onClick"):
    """fade in several shapes with one click (first on click, the rest with the previous)."""
    for i, nm in enumerate(names):
        anim(nm, trigger=first if i == 0 else "withPrevious")


def anim(name, trigger="onClick", effect="fade", dur=400, delay=0):
    """entrance animation on shape `name` of the current slide (call order = play order)."""
    if trigger == "onClick":
        _state["clicks"] = _state.get("clicks", 0) + 1
    props = {"effect": effect, "class": "entrance", "trigger": trigger, "duration": dur}
    if delay:
        props["delay"] = delay
    emit(command="add", parent=f"{sl()}/shape[@name={name}]", type="animation", props=props)


def badge(num, x, y, s=28, fill=BLUE, name=None):
    return T(x, y, s, s, str(num), size=16, font=FS, color="FFFFFF", align="c", valign="m", fill=fill, geom="ellipse", name=name)


def chip(text, x, y, w, h=32, fill=BLUE, color="FFFFFF", size=20, name=None):
    return T(x, y, w, h, text, size=size, font=FS, color=color, align="c", valign="m", fill=fill, geom="roundRect", adj="adj:val 50000", name=name)


def card(x, y, w, h, fill=TINT, r=8, name=None):
    return B(x, y, w, h, fill=fill, r=r, name=name)


def code_panel(x, y, w, h, lines, size=18, name=None):
    """navy panel with monospace lines (markup {{kw|..}} {{cm|..}} allowed)."""
    B(x, y, w, h, fill=NAVY, r=8, name=name)
    T(x + 16, y + 12, w - 32, h - 24, lines, size=size, color="FFFFFF", font=FM, line=1.05, name=(name + "_t") if name else None)


def masks(vx, vy, vw, vh):
    """four background-colored rectangles around the viewport (so a zoomed picture appears clipped)."""
    B(0, 0, W, vy, fill=BG, name="!!mk1")
    B(0, vy + vh, W, H - vy - vh, fill=BG, name="!!mk2")
    B(0, vy, vx, vh, fill=BG, name="!!mk3")
    B(vx + vw, vy, W - vx - vw, vh, fill=BG, name="!!mk4")


def zoom_pic(path, region, vp, name, alt=""):
    """place a picture so that `region` (x0,y0,x1,y1 in image px) fills viewport vp=(x,y,w,h); the rest of the
    picture overflows the viewport (use masks() afterwards). Returns the scale in pt per px."""
    iw, ih = img_size(path)
    x0, y0, x1, y1 = region
    vx, vy, vw, vh = vp
    k = min(vw / (x1 - x0), vh / (y1 - y0))
    px = vx + vw / 2 - k * (x0 + x1) / 2
    py = vy + vh / 2 - k * (y0 + y1) / 2
    _state["has_img"] = True
    emit(command="add", parent=sl(), type="picture",
         props={"src": path.replace("\\", "/"), "x": pt(px), "y": pt(py), "width": pt(iw * k), "height": pt(ih * k), "name": name, "alt": alt})
    return k


def four_points(x, y, w, items, step=80, label_color=BLUE, names=None):
    """4 ideas (label + short text) stacked; items = [(label, text)]. Returns shape names (for animation)."""
    out = []
    for i, (lb, tx) in enumerate(items):
        nm = (names[i] if names else new_name("fp"))
        T(x, y + i * step, w, step - 4, [{"text": lb, "font": FS, "color": label_color, "size": 18}, {"text": tx, "size": 20}], name=nm)
        out.append(nm)
    return out


def table(x, y, cols, header, rows, row_h, hdr_h=32, size=20, gap=GUT):
    xs = [x]
    for c in cols[:-1]:
        xs.append(xs[-1] + c + gap)
    total = sum(cols) + gap * (len(cols) - 1)
    for i, h in enumerate(header):
        T(xs[i], y, cols[i], hdr_h, h, size=size, color=SUB, font=FS, valign="m")
    HL(x, y + hdr_h, total, color=LINE_D)
    yy = y + hdr_h
    names = []
    for ri, row in enumerate(rows):
        rn = []
        for i, cell in enumerate(row):
            rn.append(T(xs[i], yy, cols[i], row_h, cell, size=size, valign="m"))
        names.append(rn)
        yy += row_h
        if ri < len(rows) - 1:
            HL(x, yy, total, color=LINE)
    return yy, names


# ---------------------------------------------------------------- slide frame
def new_slide(n, title=None, transition="fade-400"):
    _state.update(slide=n, title=title, transition=transition, idx=_state["idx"] + 1, has_img=n in FIG_IDS, has_tab=n in TABLE_IDS)
    INDEX.append({"id": n, "title": title, "part": PART_OF[n], "src": []})
    emit(command="add", parent="/", type="slide", props={"layout": "blank", "background": BG})


def finish_slide(n, notes):
    """adds title + footer on top of everything, the transition and the speaker notes."""
    title = _state["title"]
    if title:
        T(M, TITLE_Y, CW, TITLE_H, title, size=32, font=FS, line=1.0, name="Title")
        sec, who = PARTS[PART_OF[n]]
        T(M, FOOT_Y, 700, 16, f"{sec} · {who}", size=12, color=SUB, name="FooterL")
        T(W - M - 100, FOOT_Y, 100, 16, str(_state["idx"]), size=12, color=SUB, align="r", name="FooterR")
    if _state["transition"]:
        emit(command="set", path=sl(), props={"transition": _state["transition"]})
    if _state.get("srcorig"):
        INDEX[-1]["src"] = list(_state["srcorig"])
        notes = notes + chr(10) * 2 + "[Nguồn tra cứu trong repo] " + " | ".join(_state["srcorig"])
        _state["srcorig"] = []
    emit(command="add", parent=sl(), type="notes", props={"text": notes})
    nclick, nnote = _state.get("clicks", 0), notes.count("[click]")
    if nclick != nnote:
        print(f"click mismatch slide {n}: animations {nclick}, notes {nnote}")
    _state["clicks"] = 0


def build(builders, notes_text, out=OUT):
    """run builders in slide order, create the pptx. notes_text(n) -> speaker notes."""
    subprocess.run(["officecli", "close", out], capture_output=True, check=False)
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(["officecli", "create", out], check=True, capture_output=True)
    emit(command="set", path="/", props={"defaultFont": F})
    for n in sorted(builders):
        builders[n]()
        finish_slide(n, notes_text(n))
    batch = os.path.join(S, "tools", "_batch2.json")
    with open(batch, "w", encoding="utf-8") as f:
        json.dump(CMDS, f, ensure_ascii=False)
    res = subprocess.run(["officecli", "batch", out, "--input", batch, "--json"], capture_output=True, text=True, encoding="utf-8", check=False)
    txt = res.stdout
    try:
        data = json.loads(txt[txt.index("{"):])
        d = data.get("data", data)
        print("batch:", d.get("summary"))
        for it in d.get("results") or []:
            if not it.get("success", True):
                print("FAIL", it)
    except (ValueError, AttributeError):
        print(txt[-2000:], res.stderr[-1000:])
    os.remove(batch)
    subprocess.run(["officecli", "close", out], capture_output=True, check=False)
    print("built", out)
