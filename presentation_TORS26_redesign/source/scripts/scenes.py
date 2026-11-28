"""TORS'26 redesigned deck: 24 talk slides + A1-A6 (physical order 01-23, A1-A6, 24).
Every number is read from data/numbers.json (recomputed from the archived run table)."""
import json, os
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE
from pptlib import (C, POLCOL, POLCOL_L, POLCOL_D, HEAD, BODY, box, text, line, sym, picture)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = json.load(open(os.path.join(ROOT, "data", "numbers.json")))
U = json.load(open(os.path.join(ROOT, "data", "unit_sensitivity.json")))
EXT = json.load(open(os.path.join(ROOT, "data", "extension_summary.json")))
import csv as _csv
EXT_PAIRED = list(_csv.DictReader(open(os.path.join(ROOT, "data", "extension_paired_sp_teco10.csv"))))
ASSETS = os.path.join(ROOT, "assets")
L, WIN, TIES, MARG, CTX = N["ladder"], N["winners"], N["ties"], N["margins"], N["context_table"]
PH, LODO, LODOP = N["physical"], N["lodo"], N["lodo_pooled"]
f5 = lambda x: f"{x:.5f}"
RR = 0.13
INK, NAVY, TEAL = C["ink"], C["navy"], C["teal"]

# ------------------------------------------------------------------ outline / chapters
STOPS = ["Problem", "Experimental design", "Policy regimes", "Decision value", "Generalisation", "Conclusion"]
CHAPTER = {}
for i, (a, b) in enumerate([(3, 4), (5, 10), (11, 13), (14, 18), (19, 22), (23, 23)]):
    for n in range(a, b + 1):
        CHAPTER[n] = i
SLIDES_OF = ["03–04", "05–10", "11–13", "14–18", "19–22", "23"]
TEASER = ["Same network, different demand", "24 contexts, 432 paired runs, one score", "Where the preferred policy changes",
          "What a selector recovers", "What survives an unseen demand level", "Answer and scope"]


def number(D, label):
    dark = D.dark
    t = label if label.startswith("A") else f"{int(label[1:]):02d} / 24"
    text(D, 11.83, 6.98, 1.12, 0.36, t, size=15, bold=True, color=(C["d_text"] if dark else NAVY), align="r",
         anchor="m", name="slide_number")


def chapter_marker(D, n):
    ci = CHAPTER[n]
    dark = D.dark
    acc = C["d_teal"] if dark else TEAL
    off = C["d_line"] if dark else "B9C2C0"
    line(D, 0.62, 0.44, 0.62 + 5 * 0.26, 0.44, off, 1.25, name="chap_line")
    for k in range(6):
        r = 0.15 if k == ci else 0.09
        box(D, 0.62 + k * 0.26 - r / 2, 0.44 - r / 2, r, r, fill=(acc if k <= ci else (C["navy"] if dark else C["bg"])),
            line=(acc if k <= ci else off), lw=1.0, shape=MSO_SHAPE.OVAL, name=f"chap_dot{k+1}")
    text(D, 2.12, 0.29, 6.0, 0.32, [[(f"{ci+1}  ", {"bold": True, "color": acc}),
                                     (STOPS[ci].upper(), {"bold": True, "color": (C["d_muted"] if dark else C["grey"])})]],
         size=13, name="chap_label")


def header(D, n, title, src=None, annex=None, title_size=36):
    chapter_marker(D, n)
    if title:
        text(D, 0.6, 0.62, 12.1, 0.85, title, size=title_size, bold=True, font=HEAD,
             color=(C["d_text"] if D.dark else NAVY), name="title", anchor="m")
    if src:
        text(D, 0.6, 7.04, 10.0, 0.3, src, size=11, color=(C["d_muted"] if D.dark else C["grey2"]), name="footer_source")
    if annex:
        b = text(D, 10.6, 6.99, 1.12, 0.34, f"{annex}  ›", size=13, bold=True, color=TEAL, fill=C["teal_l"],
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, align="c", anchor="m", name=f"link_{annex}")
        D.link(b, annex)
    number(D, f"s{n:02d}")


# ------------------------------------------------------------------ network
def network(D, cols, rows, ox, dx_, jsz=0.2, dark=False, lw=2.0, prefix="net_", restr=False, bgflow=False,
            names=True, node=0.46, lane_scale=2.1, line_col=None, at=None):
    """3 x 4 signalised mesh. Junctions are hollow circles. With names=True the O node, D node and the O-D
    central line get the persistent Morph names !!O, !!D and !!od."""
    lc = line_col or (C["d_line"] if dark else "9AA9B0")
    jc = C["d_text"] if dark else NAVY
    yc = rows[1]
    lanes = {0: lw, 1: lw, 2: lw * lane_scale}
    for r, y in enumerate(rows):
        if r == 1:
            continue
        for c in range(3):
            line(D, cols[c], y, cols[c + 1], y, lc, lanes[r], name=f"{prefix}h{r}{c}", at=at)
    for c, x in enumerate(cols):
        line(D, x, rows[0], x, rows[1], lc, lw, name=f"{prefix}vu{c}", at=at)
        line(D, x, rows[1], x, rows[2], lc, lw, name=f"{prefix}vl{c}", at=at)
    line(D, ox, yc, dx_, yc, lc, lw * 1.25, name=("!!od" if names else f"{prefix}od"), at=at)
    if bgflow:
        for c in (1, 2):
            x = cols[c]
            line(D, x, rows[0] - 0.55, x, rows[0], lc, lw, dash=MSO_LINE.DASH, name=f"{prefix}bgN{c}", at=at)
            line(D, x, rows[2], x, rows[2] + 0.55, lc, lw, dash=MSO_LINE.DASH, name=f"{prefix}bgS{c}", at=at)
    if restr:
        mx = (cols[1] + cols[2]) / 2
        for r, y in enumerate(rows):
            box(D, mx - 0.22, y - 0.075, 0.44, 0.15, fill=C["coral"], name=f"{prefix}restr{r}", at=at)
    for r, y in enumerate(rows):
        for c, x in enumerate(cols):
            box(D, x - jsz / 2, y - jsz / 2, jsz, jsz, fill=(C["navy"] if dark else C["white"]), line=jc, lw=1.5,
                shape=MSO_SHAPE.OVAL, name=f"{prefix}j{r}{c}", at=at)
    for lab, x in (("O", ox), ("D", dx_)):
        text(D, x - node / 2, yc - node / 2, node, node, lab, size=(18 if node >= 0.45 else (14 if node >= 0.34 else 10)), bold=True,
             color=C["white"], fill=(C["teal"] if not dark else "1E8C85"), shape=MSO_SHAPE.OVAL, align="c", anchor="m",
             name=(f"!!{lab}" if names else f"{prefix}node{lab}"), at=at)


# ------------------------------------------------------------------ context grid
GX0, CW, CG = 2.45, 1.16, 0.07
GY0, RH, RG = 2.42, 1.0, 0.1
DEM = [720, 1200, 1680]
RES = ["None", "U", "C", "L"]
RES_LAB = {"None": "No restriction", "U": "Upper", "C": "Central", "L": "Lower"}
SIG = ["Balanced", "Arterial"]
SIG_LAB = {"Balanced": "Balanced", "Arterial": "Arterial"}


def ctx_id(q, r, s):
    return f"D{DEM.index(q) * 8 + RES.index(r) * 2 + SIG.index(s) + 1:03d}"


def cell_xy(cid):
    i = int(cid[1:]) - 1
    return GX0 + (i % 8) * (CW + CG), GY0 + (i // 8) * (RH + RG)


def grid_frame(D, at_res=None, at_sig=None, skip_rows=(), row_color=None):
    for k, q in enumerate(DEM):
        if q in skip_rows:
            continue
        y = GY0 + k * (RH + RG)
        text(D, 0.6, y + 0.2, 1.8, 0.6, [[(f"{q:,}", {"bold": True, "size": 24}), (" veh/h", {"size": 17, "color": C["grey"]})]],
             size=22, color=(row_color or NAVY), name=f"rowlab{q}")
    for k, r in enumerate(RES):
        x = GX0 + 2 * k * (CW + CG)
        text(D, x, 1.58, 2 * CW + CG, 0.38, RES_LAB[r], size=20, bold=True, color=NAVY, align="c", name=f"reslab{r}",
             at=at_res)
        for j, s in enumerate(SIG):
            text(D, x + j * (CW + CG), 1.97, CW, 0.34, SIG_LAB[s], size=17, color=C["grey"], align="c",
                 name=f"siglab{r}{s}", at=at_sig)


def cell(D, cid, x=None, y=None, state="neutral", prefix="!!", at=None, delay=0, move=None, dots=False, show_unc=True):
    if x is None:
        x, y = cell_xy(cid)
    pol = WIN[cid][0]
    kw = dict(at=at, delay=delay, move=move)
    if state == "neutral":
        box(D, x, y, CW, RH, fill=C["tile"], line=C["rule"], lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR,
            name=f"{prefix}cell_{cid}", **kw)
        text(D, x + 0.07, y + 0.05, 0.6, 0.25, cid, size=11, color=C["grey2"], name=f"{prefix}id_{cid}", **kw)
        if dots:
            for k in range(3):
                box(D, x + 0.33 + k * 0.2, y + RH - 0.32, 0.14, 0.14, fill=C["navy"], shape=MSO_SHAPE.OVAL,
                    name=f"{prefix}rep{k+1}_{cid}", **kw)
        return
    box(D, x, y, CW, RH, fill=POLCOL_L[pol], line=POLCOL[pol], lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR,
        name=f"{prefix}cell_{cid}", **kw)
    text(D, x + 0.07, y + 0.05, 0.6, 0.25, cid, size=11, color=C["grey"], name=f"{prefix}id_{cid}", **kw)
    sym(D, pol, x + CW / 2, y + 0.38, 0.32, name=f"{prefix}sym_{cid}", **kw)
    text(D, x, y + 0.6, CW, 0.34, pol, size=18, bold=True, color=POLCOL_D[pol], align="c", name=f"{prefix}lab_{cid}", **kw)
    if cid in TIES:
        sym(D, "TECO10", x + CW - 0.2, y + 0.2, 0.24, name=f"{prefix}tie_{cid}", outline=C["white"], **kw)
    if show_unc and not MARG[cid]["resolved"]:
        box(D, x - 0.04, y - 0.04, CW + 0.08, RH + 0.08, line=C["coral"], lw=2.0, dash=MSO_LINE.DASH,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR, name=f"{prefix}unc_{cid}", **kw)


def map_legend(D, y=5.86, at=None):
    for pol, x, w in (("SP", 0.6, 0.75), ("DTT", 1.65, 0.85), ("TECO10", 2.8, 1.25)):
        sym(D, pol, x + 0.15, y + 0.2, 0.28, at=at, name=f"leg_{pol}")
        text(D, x + 0.4, y + 0.02, w, 0.36, pol, size=18, color=INK, at=at, name=f"leglab_{pol}")
    sym(D, "TECO10", 4.45, y + 0.2, 0.22, outline=C["white"], at=at, name="leg_tie")
    text(D, 4.65, y + 0.02, 3.6, 0.36, "corner diamond: SP and TECO10 tie", size=17, color=C["grey"], at=at,
         name="leglab_tie")
    box(D, 8.35, y + 0.05, 0.36, 0.3, line=C["coral"], lw=2, dash=MSO_LINE.DASH, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        radius=0.2, at=at, name="leg_unc")
    text(D, 8.82, y + 0.02, 3.95, 0.36, "dashed: SP–DTT margin within 2 SE", size=17, color=C["grey"], at=at,
         name="leglab_unc")


# ------------------------------------------------------------------ small pieces
def card(D, x, y, w, h, fill=C["white"], line_=C["rule"], name=None, at=None, lw=1.0, radius=0.06):
    return box(D, x, y, w, h, fill=fill, line=line_, lw=lw, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius,
               name=name, at=at)


def stop(D, x, y, d, num, name, at=None, fill=TEAL, size=18, fcol=C["white"]):
    return text(D, x - d / 2, y - d / 2, d, d, str(num), size=size, bold=True, color=fcol, fill=fill,
                shape=MSO_SHAPE.OVAL, align="c", anchor="m", name=name, at=at)


def hbracket(D, x1, x2, y, color, name, at=None, tick=0.16, lw=2.0, delay=0):
    """Horizontal bracket |----| between x1 and x2 at height y (ticks point down)."""
    line(D, x1, y, x2, y, color, lw, name=f"{name}_bar", at=at, delay=delay)
    line(D, x1, y, x1, y + tick, color, lw, name=f"{name}_t1", at=at, delay=delay)
    line(D, x2, y, x2, y + tick, color, lw, name=f"{name}_t2", at=at, delay=delay)


def vbracket(D, x, y1, y2, color, name, at=None, tick=0.16, lw=2.0, delay=0):
    """Vertical bracket between y1 and y2 at x (ticks point left), same style as hbracket."""
    line(D, x, y1, x, y2, color, lw, name=f"{name}_bar", at=at, delay=delay)
    line(D, x - tick, y1, x, y1, color, lw, name=f"{name}_t1", at=at, delay=delay)
    line(D, x - tick, y2, x, y2, color, lw, name=f"{name}_t2", at=at, delay=delay)


def pill(D, x, y, w, h, t, color, fill, size=18, name=None, at=None, delay=0, bold=True):
    return text(D, x, y, w, h, t, size=size, bold=bold, color=color, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
                radius=0.5, align="c", anchor="m", name=name, at=at, delay=delay)


def logos_row(D, y, h_scale=1.0, x0=0.6, x1=12.73, name="logo"):
    items = [("logo_sfax.png", 1.05, "University of Sfax logo"), ("logo_isgi.png", 0.9, "ISGI Sfax logo"),
             ("logo_olid.png", 1.05, "OLID Laboratory logo"),
             ("logo_eiffel.png", 0.8, "Université Gustave Eiffel, COSYS department logo")]
    from PIL import Image
    dims = []
    for f, h, d in items:
        im = Image.open(os.path.join(ASSETS, f))
        hh = h * h_scale
        dims.append((f, hh * im.width / im.height, hh, d))
    gap = (x1 - x0 - sum(w for _, w, _, _ in dims)) / (len(dims) - 1)
    x = x0
    hmax = max(h for _, _, h, _ in dims)
    for f, w, h, d in dims:
        picture(D, os.path.join(ASSETS, f), x, y + (hmax - h) / 2, w=w, h=h, name=f"{name}_{f[5:-4]}", descr=d)
        x += w + gap


# ======================================================================= TALK SLIDES
def s01(D):
    D.slide("s01")
    box(D, 0, 0, 13.333, 1.42, fill=C["white"], name="logo_band")
    line(D, 0, 1.42, 13.333, 1.42, C["rule"], 1.0, name="logo_band_rule")
    logos_row(D, 0.19)
    text(D, 0.6, 1.78, 8.0, 0.36, "IC_TORS’26   ·   SUBMISSION 769337", size=16, bold=True, color=TEAL, name="event")
    text(D, 0.6, 2.22, 7.7, 2.35, "Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation "
         "Limits in a Signalised Network", size=34, bold=True, font=HEAD, color=NAVY, spacing=0.95, name="paper_title")
    text(D, 0.6, 4.8, 7.8, 0.45, [[("Mohamed Yessine Naifar", {"bold": True}), (" ¹ ²", {}), ("     Ahmed Frikha", {}),
                                   (" ¹", {}), ("     Nadir Farhi", {}), (" ²", {})]], size=21, color=INK, name="authors")
    text(D, 0.6, 5.35, 7.8, 0.9, ["¹ OLID Laboratory, ISGIS, University of Sfax, Tunisia",
                                  "² COSYS-GRETTIA, Université Gustave Eiffel, France"], size=17, color=C["grey"],
         after=2, name="affiliations")
    network(D, cols=[9.35, 10.3, 11.25, 12.2], rows=[2.6, 3.55, 4.5], ox=8.75, dx_=12.8, jsz=0.17, lw=1.5, node=0.36)
    text(D, 8.6, 5.0, 4.3, 0.3, "the synthetic signalised network studied", size=13, italic=True, color=C["grey2"],
         align="c", name="net_caption")
    number(D, "s01")


def s02(D):
    D.slide("s02", transition=("morph", 900))
    text(D, 0.6, 0.55, 12.1, 0.9, "Outline", size=40, bold=True, font=HEAD, color=NAVY, name="title")
    y = 3.35
    xs = [1.95, 3.9, 5.85, 7.8, 9.75, 11.7]
    line(D, 0.85, y, 12.65, y, TEAL, 3.0, name="!!od")
    for lab, x in (("O", 0.85), ("D", 12.65)):
        text(D, x - 0.23, y - 0.23, 0.46, 0.46, lab, size=16, bold=True, color=C["white"], fill=TEAL, shape=MSO_SHAPE.OVAL,
             align="c", anchor="m", name=f"!!{lab}")
    for k, (x, s) in enumerate(zip(xs, STOPS)):
        stop(D, x, y, 0.72, k + 1, f"stop{k+1}", size=22, fill=C["white"], fcol=TEAL)
        box(D, x - 0.36, y - 0.36, 0.72, 0.72, line=TEAL, lw=3.0, shape=MSO_SHAPE.OVAL, name=f"stop_ring{k+1}")
        text(D, x - 1.0, 1.75, 2.0, 1.1, s, size=22, bold=True, color=NAVY, align="c", anchor="b", name=f"stop_name{k+1}")
        text(D, x - 0.97, 3.95, 1.94, 1.25, TEASER[k], size=18, color=INK, align="c", name=f"stop_teaser{k+1}")
        text(D, x - 1.0, 5.25, 2.0, 0.35, ("slide " if "–" not in SLIDES_OF[k] else "slides ") + SLIDES_OF[k], size=14,
             color=C["grey2"], align="c",
             name=f"stop_slides{k+1}")
    text(D, 0.6, 6.15, 12.1, 0.45, "Question slides A1–A6 follow the conclusion and are reachable from the closing slide.",
         size=15, italic=True, color=C["grey"], align="c", name="annex_note")
    number(D, "s02")


NET3 = dict(cols=[2.6, 5.1, 7.6, 10.1], rows=[1.95, 3.0, 4.05], ox=1.05, dx_=11.65)


def s03(D):
    D.slide("s03", dark=True, transition=("morph", 900))
    header(D, 3, "Same network, different demand",
           src="Simulated means over the 8 contexts at 1,680 veh/h × 3 paired replications (primary flow). Entry delay: "
               "time a vehicle waits before it can enter the network.")
    network(D, **NET3, jsz=0.22, dark=True, lw=2.0)
    yc = NET3["rows"][1]
    text(D, 8.4, 0.5, 4.33, 0.95, [[("720", {"bold": True, "size": 44}), (" veh/h", {"size": 22, "color": C["d_muted"]})]],
         color=C["d_text"], align="r", anchor="m", name="read720")
    line(D, 1.4, yc - 0.3, 11.3, yc - 0.3, C["d_teal"], 1.5, arrow=True, name="flow720")
    # click 1: 1,680
    text(D, 8.4, 0.5, 4.33, 0.95, [[("1,680", {"bold": True, "size": 44}), (" veh/h", {"size": 22, "color": C["d_muted"]})]],
         color=C["d_text"], fill=C["navy"], align="r", anchor="m", name="read1680", at=1)
    line(D, 1.4, yc - 0.3, 11.3, yc - 0.3, C["d_teal"], 6.0, arrow=True, name="flow1680", at=1)
    for k in range(6):
        box(D, NET3["ox"] - 0.07, yc - 0.48 - k * 0.2, 0.14, 0.14, fill=C["d_muted"], shape=MSO_SHAPE.OVAL,
            name=f"queue{k+1}", at=1, delay=k * 60)
    text(D, 1.3, 1.6, 2.8, 0.3, "queue at entry (schematic)", size=13, color=C["d_muted"], name="queue_lab", at=1)
    # click 2: entry delays on one axis
    X0, X1, VM = 2.6, 11.6, 500.0
    def X(v): return X0 + v / VM * (X1 - X0)
    text(D, 0.6, 4.42, 9.0, 0.4, "Mean entry delay at 1,680 veh/h", size=20, bold=True, color=C["d_text"], name="bar_title", at=2)
    for k, (pol, v, col) in enumerate((("SP", 447.5, C["d_sp"]), ("DTT", 6.3, C["d_dtt"]))):
        y = 4.9 + k * 0.56
        sym(D, pol, 0.8, y + 0.22, 0.32, dark=True, name=f"bsym_{pol}", at=2)
        text(D, 1.05, y, 1.4, 0.44, pol, size=20, bold=True, color=col, anchor="m", name=f"blab_{pol}", at=2)
        box(D, X0, y + 0.05, max(X(v) - X0, 0.03), 0.34, fill=col, name=f"bar_{pol}", at=2, eff="wipe_left", dur=800)
        text(D, X(v) + 0.12, y - 0.04, 1.6, 0.52, f"{v:.1f} s", size=24, bold=True, color=C["d_text"], anchor="m",
             name=f"bval_{pol}", at=2, delay=600)
    line(D, X0, 6.0, X1, 6.0, C["d_line"], 1.0, name="bar_axis", at=2)
    for v in (0, 100, 200, 300, 400, 500):
        text(D, X(v) - 0.35, 6.03, 0.7, 0.28, f"{v}", size=12, color=C["d_muted"], align="c", name=f"bt{v}", at=2)
    # click 3: the question
    text(D, 0.6, 6.45, 11.2, 0.48, "When should the operator switch policies, and what is it worth?", size=22, italic=True,
         bold=True, font=HEAD, color=C["d_teal"], name="question", at=3)


def s04(D):
    D.slide("s04")
    header(D, 4, "One policy per episode, one route per departure",
           src="Problem statement. The study evaluates the first decision; the routing policies themselves are not modified.")
    card(D, 0.6, 1.62, 12.13, 2.5, name="lvl1_card")
    text(D, 0.85, 1.72, 9.0, 0.42, [[("Level 1 · ", {"bold": True, "color": TEAL}), ("before the episode", {"bold": True})]],
         size=22, color=NAVY, name="lvl1_title")
    for k, lab in enumerate(("scheduled demand", "announced restriction", "signal plan")):
        y = 2.3 + k * 0.58
        pill(D, 0.9, y, 2.9, 0.48, lab, INK, C["tile"], size=19, bold=False, name=f"input{k}")
        line(D, 3.85, y + 0.24, 4.6, 3.12, C["grey2"], 1.5, arrow=(k == 1), name=f"in_arrow{k}")
    text(D, 4.65, 2.62, 2.25, 1.0, [[("selector", {"bold": True, "size": 24})], [("R0–R5, slide 10", {"size": 14})]],
         size=20, color=C["white"], fill=TEAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, align="c", anchor="m",
         name="selector")
    line(D, 6.95, 3.12, 7.75, 3.12, TEAL, 2.5, arrow=True, name="sel_arrow")
    for k, pol in enumerate(("SP", "DTT", "TECO10")):
        x = 8.4 + k * 1.45
        sym(D, pol, x, 2.95, 0.5, name=f"opt_{pol}")
        text(D, x - 0.7, 3.27, 1.4, 0.36, pol, size=18, bold=True, color=POLCOL_D[pol], align="c", name=f"optlab_{pol}")
    box(D, 9.35, 2.45, 1.0, 1.25, line=TEAL, lw=2.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18, name="active_ring")
    text(D, 7.9, 3.68, 4.7, 0.36, "one policy for the whole episode (e.g. DTT)", size=16, color=C["grey"], align="c",
         name="active_note")
    # click 1: level 2
    card(D, 0.6, 4.28, 12.13, 1.65, name="lvl2_card", at=1)
    text(D, 0.85, 4.38, 9.0, 0.42, [[("Level 2 · ", {"bold": True, "color": TEAL}), ("at each departure", {"bold": True})]],
         size=22, color=NAVY, name="lvl2_title", at=1)
    pill(D, 0.9, 5.05, 2.9, 0.5, "a vehicle departs", INK, C["tile"], size=19, bold=False, name="veh", at=1)
    line(D, 3.85, 5.3, 4.65, 5.3, C["grey2"], 1.5, arrow=True, name="veh_arrow", at=1)
    sym(D, "DTT", 5.1, 5.3, 0.48, name="assign_sym", at=1)
    text(D, 5.5, 5.06, 2.6, 0.5, "assigns one route", size=19, color=INK, anchor="m", name="assign_lab", at=1)
    xs = [8.4, 9.4, 10.4, 11.4, 12.35]
    for k in range(4):
        line(D, xs[k], 5.35, xs[k + 1], 5.35, "B9C2C0", 1.5, name=f"r_h{k}", at=1)
    for nm, a, b, c, d_, dl in (("r_a", xs[0], 5.35, xs[1], 4.92, 0), ("r_b", xs[1], 4.92, xs[3], 4.92, 200),
                                ("r_c", xs[3], 4.92, xs[4], 5.35, 400)):
        line(D, a, b, c, d_, C["dtt"], 3.0, name=nm, at=1, eff="wipe_left", delay=dl)
    for lab, x in (("O", xs[0]), ("D", xs[4])):
        text(D, x - 0.2, 5.15, 0.4, 0.4, lab, size=14, bold=True, color=C["white"], fill=TEAL, shape=MSO_SHAPE.OVAL,
             align="c", anchor="m", name=f"r_{lab}", at=1)
    text(D, 8.2, 5.55, 4.4, 0.3, "route sketch (schematic)", size=13, color=C["grey2"], align="c", name="r_note", at=1)
    text(D, 0.6, 6.1, 12.1, 0.8, [[("Contribution: ", {"bold": True, "color": C["teal_d"]}),
                                   ("on one controlled network, we measure when the preferred policy changes, how much a "
                                    "pre-episode selector recovers, and where that value stops.", {})]], size=21, color=INK,
         name="contribution")


def s05(D):
    D.slide("s05")
    header(D, 5, "One controlled signalised network",
           src="Schematic redrawn from the manuscript settings: restriction segment 150 m at speed ratio 0.35; four "
               "background streams of 200 veh/h each.", annex="A1")
    cols, rows = [2.05, 4.35, 6.65, 8.95], [2.55, 3.8, 5.05]
    network(D, cols, rows, ox=0.95, dx_=10.05, jsz=0.3, lw=2.5, prefix="n5_", restr=True, bgflow=True, names=False,
            node=0.62, lane_scale=2.2)
    for k, (a, b) in enumerate((("Upper corridor", "40 km/h · 1 lane"), ("Central corridor", "50 km/h · 1 lane · shortest"),
                                ("Lower corridor", "60 km/h · 2 lanes"))):
        text(D, 10.5, rows[k] - 0.4, 2.3, 0.8, [[(a, {"bold": True, "size": 19})], [(b, {"size": 15, "color": C["grey"]})]],
             size=19, color=NAVY, anchor="m", name=f"corr{k}", spacing=0.9)
    text(D, 0.6, 5.68, 9.5, 0.32, "junction spacing 400 m between columns, 300 m between rows", size=14, italic=True,
         color=C["grey2"], name="spacing")
    stats = [("1", "primary O–D pair"), ("12", "signalised junctions"), ("3", "restriction sites, at most one active"),
             ("29", "legal routes from O to D")]
    for k, (v, t) in enumerate(stats):
        x = 0.6 + k * 3.08
        text(D, x, 6.05, 0.95, 0.75, v, size=36, bold=True, font=HEAD, color=TEAL, anchor="m", name=f"stat{k}")
        text(D, x + 0.95, 6.05, 2.05, 0.75, t, size=17, color=INK, anchor="m", name=f"statlab{k}")
    box(D, 6.5, 1.66, 0.44, 0.15, fill=C["coral"], name="leg_restr")
    text(D, 7.02, 1.55, 1.8, 0.35, "restriction site", size=15, color=C["grey"], name="leg_restr_lab")
    line(D, 8.85, 1.74, 9.3, 1.74, "9AA9B0", 2.5, dash=MSO_LINE.DASH, name="leg_bg")
    text(D, 9.38, 1.55, 1.7, 0.35, "background flow", size=15, color=C["grey"], name="leg_bg_lab")
    box(D, 11.12, 1.6, 0.26, 0.26, fill=C["white"], line=NAVY, lw=1.5, shape=MSO_SHAPE.OVAL, name="leg_j")
    text(D, 11.45, 1.55, 1.3, 0.35, "junction", size=15, color=C["grey"], name="leg_j_lab")


def mini_net(D, x0, y0, prefix, w=3.3, h=1.3, at=None):
    cols = [x0 + 0.45 + k * (w - 0.9) / 3 for k in range(4)]
    rows = [y0, y0 + h / 2, y0 + h]
    network(D, cols, rows, ox=x0 + 0.05, dx_=x0 + w - 0.05, jsz=0.13, lw=1.25, prefix=prefix, names=False, node=0.28,
            lane_scale=1.8, at=at)
    return cols, rows


def s06(D):
    D.slide("s06")
    header(D, 6, "Three routing objectives, chosen once per episode",
           src="Policy definitions. DTT and TECO10 use travel-time estimates from the last complete 60-s interval. Route "
               "sketches are illustrative, not recorded routes.")
    specs = [("SP", "Shortest path", "minimises route distance", None),
             ("DTT", "Dynamic travel time", "minimises estimated travel time", 1),
             ("TECO10", "Time-constrained eco-routing", "minimises estimated CO₂ within 10% of the fastest estimated time", 2)]
    for k, (pol, full, obj, at) in enumerate(specs):
        x = 0.6 + k * 4.13
        card(D, x, 1.62, 3.9, 5.18, name=f"pc_{pol}", at=at)
        sym(D, pol, x + 0.5, 2.12, 0.55, name=f"psym_{pol}", at=at)
        text(D, x + 0.95, 1.8, 2.9, 0.48, pol, size=28, bold=True, color=POLCOL_D[pol], name=f"pname_{pol}", at=at)
        text(D, x + 0.95, 2.27, 2.9, 0.36, full, size=15, color=C["grey"], name=f"pfull_{pol}", at=at)
        text(D, x + 0.3, 2.75, 3.35, 1.15, obj, size=21, bold=True, color=INK, name=f"pobj_{pol}", at=at, spacing=0.95)
        if pol == "TECO10":
            continue
        cols, rows = mini_net(D, x + 0.3, 4.15, f"m{k}_", at=at)
        if pol == "SP":
            line(D, x + 0.35, rows[1], x + 3.55, rows[1], POLCOL[pol], 4.0, name="route_SP")
            text(D, x + 0.3, 5.75, 3.35, 0.9, "the central corridor is the shortest route", size=16, color=C["grey"],
                 name="note_SP")
        elif pol == "DTT":
            pts = [(x + 0.35, rows[1]), (cols[0], rows[1]), (cols[0], rows[2]), (cols[3], rows[2]), (cols[3], rows[1]),
                   (x + 3.55, rows[1])]
            for j in range(len(pts) - 1):
                line(D, *pts[j], *pts[j + 1], POLCOL[pol], 4.0, name=f"route_DTT{j}", at=at, eff="wipe_left", delay=j * 120)
            text(D, x + 0.3, 5.75, 3.35, 0.9, "can detour when the estimated time is lower (illustrative)", size=16,
                 color=C["grey"], name="note_DTT", at=at)
    # TECO10 allowance with correctly labelled reference
    x0, sc = 8.95, 2.45
    for j, (v, chosen) in enumerate(((1.00, False), (1.05, True), (1.18, False))):
        y = 4.22 + j * 0.36
        box(D, x0, y, v * sc, 0.24, fill=(C["teco"] if chosen else ("C9D0CD" if v > 1.10 else "9DAAA8")),
            name=f"al_bar{j}", at=2, eff="wipe_left", delay=j * 100)
    line(D, x0 + 1.0 * sc, 4.1, x0 + 1.0 * sc, 5.35, C["grey"], 1.25, name="al_ref", at=2)
    line(D, x0 + 1.1 * sc, 4.1, x0 + 1.1 * sc, 5.35, C["teco_d"], 2.0, dash=MSO_LINE.DASH, name="al_limit", at=2)
    text(D, x0 - 0.1, 5.4, 2.6, 0.3, "fastest estimated time", size=13, color=C["grey"], align="r", name="al_ref_lab", at=2)
    text(D, x0 + 1.1 * sc - 0.05, 5.4, 1.3, 0.3, "× 1.10", size=14, bold=True, color=C["teco_d"], name="al_lim_lab", at=2)
    text(D, 8.9, 5.8, 3.35, 0.9, "green: lowest estimated CO₂ among routes inside the limit (schematic bars)", size=16,
         color=C["grey"], name="note_TECO10", at=2)


def s07(D):
    D.slide("s07")
    header(D, 7, "Twenty-four contexts, all known before the episode",
           src="Experimental design. Both signal plans use a 60-s cycle: balanced ≈ 26 s / 26 s green, arterial priority "
               "≈ 36 s / 16 s.", annex="A1")
    grid_frame(D, at_res=1, at_sig=2)
    for k, q in enumerate(DEM):
        y = GY0 + k * (RH + RG)
        box(D, GX0, y, 8 * CW + 7 * CG, RH, fill="E2E4DE", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, name=f"band{q}")
        for r in range(4):
            box(D, GX0 + 2 * r * (CW + CG), y, 2 * CW + CG, RH, fill="E8E9E3", line=C["rule"],
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1, name=f"blk{q}{r}", at=1)
    for q in DEM:
        for r in RES:
            for s in SIG:
                cell(D, ctx_id(q, r, s), prefix="g7_", at=2)
    text(D, 0.6, 5.82, 12.1, 0.5, [[("3", {"bold": True, "color": TEAL}), (" demand levels  ×  ", {}),
                                    ("4", {"bold": True, "color": TEAL}), (" restriction settings  ×  ", {}),
                                    ("2", {"bold": True, "color": TEAL}), (" signal plans  =  ", {}),
                                    ("24 contexts", {"bold": True, "color": TEAL})]], size=24, align="c", color=INK,
         name="equation", at=2)
    text(D, 0.6, 6.4, 12.1, 0.45, [[("432 runs ", {"bold": True}), ("= 24 contexts × 6 configurations × 3 paired seeds; "
                                     "each seed gives every configuration the same traffic", {})]],
         size=17, color=C["grey"], align="c", name="runs_line")


def s08(D):
    D.slide("s08")
    header(D, 8, "Same traffic, six routing configurations",
           src="Run inventory: 432 main-campaign runs, all completed. A separate 232-run route-probe campaign screened the "
               "emission estimator (A5).", annex="A1")
    card(D, 0.6, 2.75, 2.25, 1.7, fill=C["tile"], name="ctx_box")
    text(D, 0.6, 2.85, 2.25, 1.5, [[("one context", {"bold": True, "size": 22})], [("e.g. D009", {"size": 16})],
                                   [("1,200 veh/h · none · balanced", {"size": 13})]], size=20, color=NAVY, align="c",
         anchor="m", name="ctx_lab")
    groups = [("Decision portfolio", ["SP", "DTT", "TECO10"], TEAL), ("Allowance sensitivity", ["TECO05", "TECO15"], C["grey"]),
              ("Diagnostic", ["ECO"], C["grey"])]
    y = 1.6
    ys = []
    for g, items, col in groups:
        text(D, 3.55, y, 3.3, 0.32, g, size=16, bold=True, color=col, name=f"g_{g[:4]}")
        y += 0.34
        for it in items:
            pol = it if it in POLCOL else None
            box(D, 3.55, y, 2.6, 0.44, fill=(POLCOL_L[pol] if pol else C["white"]), line=(POLCOL[pol] if pol else C["grey2"]),
                lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, name=f"cfg_{it}")
            if pol:
                sym(D, pol, 3.85, y + 0.22, 0.26, name=f"cfgsym_{it}")
            text(D, 4.15, y, 1.95, 0.44, it, size=18, bold=True, color=(POLCOL_D[pol] if pol else C["grey"]), anchor="m",
                 name=f"cfglab_{it}")
            line(D, 2.85, 3.6, 3.55, y + 0.22, "B9C2C0", 1.0, name=f"cx_{it}")
            ys.append((it, y + 0.22))
            y += 0.5
        y += 0.08
    # seeds
    for it, yy in ys:
        line(D, 6.15, yy, 6.7, yy, "B9C2C0", 1.0, name=f"sx_{it}")
        for j in range(3):
            box(D, 6.75 + j * 0.3, yy - 0.1, 0.2, 0.2, fill=NAVY, shape=MSO_SHAPE.OVAL, name=f"seed_{it}_{j}")
    text(D, 6.55, 1.62, 1.5, 0.34, "3 seeds", size=16, bold=True, color=NAVY, align="c", name="seed_head")
    card(D, 8.55, 1.95, 4.18, 3.3, name="pair_card")
    text(D, 8.8, 2.05, 3.75, 3.1, [[("Paired seeds", {"bold": True, "size": 22, "color": TEAL})],
                                   [("seeds 8101, 8102, 8103: the same exogenous traffic manifest in every configuration", {})],
                                   [("routing can still change realised movements and entry delays", {"color": C["grey"]})]],
         size=18, color=INK, after=6, name="pair_text")
    text(D, 0.6, 5.85, 12.13, 0.95, [[("Averaging the three seeds gives one outcome per context and policy: ", {"bold": True}),
                                      ("24 decision cases for the selector, not 432.", {})]], size=21, color=C["teal_d"],
         fill=C["teal_l"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, margin=0.25, anchor="m", name="cases")


def s09(D):
    D.slide("s09")
    header(D, 9, [[("One score per context and policy: time and CO", {}), ("2", {"sub": True})]],
           src="Fixed references are benchmark-wide means over 24 contexts × 3 portfolio policies; outcomes are averaged "
               "over the three replications before scoring.", annex="A5")
    def term(y, a, unit, ref, key):
        text(D, 0.6, y, 3.4, 1.05, [[(a, {"bold": True})], [(unit, {"size": 15, "color": C["d_muted"]})]], size=21,
             color=C["white"], fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, align="c", anchor="m",
             name=f"term_{key}")
        text(D, 4.05, y, 0.5, 1.05, "÷", size=36, color=C["grey"], align="c", anchor="m", name=f"div_{key}")
        text(D, 4.6, y, 2.6, 1.05, [[(ref, {"bold": True, "size": 26})], [("fixed reference", {"size": 15, "color": C["grey"]})]],
             size=22, color=NAVY, fill=C["white"], line=C["rule"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15,
             align="c", anchor="m", name=f"ref_{key}")
        text(D, 7.25, y, 1.1, 1.05, "× 0.5", size=26, bold=True, color=TEAL, align="c", anchor="m", name=f"w_{key}")
    term(1.85, "mean journey time", "s per measured vehicle", "542.844 s", "t")
    text(D, 3.6, 2.95, 1.4, 0.6, "+", size=36, bold=True, color=C["grey"], align="c", anchor="m", name="plus")
    term(3.55, "mean tailpipe CO₂", "g per measured vehicle", "1,263.515 g", "c")
    line(D, 8.4, 2.38, 9.05, 3.2, C["grey2"], 1.5, name="j1")
    line(D, 8.4, 4.08, 9.05, 3.3, C["grey2"], 1.5, name="j2")
    text(D, 9.1, 2.5, 3.63, 1.55, [[("normalised cost", {"bold": True, "size": 26})], [("dimensionless · lower is better", {"size": 16})]],
         size=24, color=C["white"], fill=TEAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, align="c", anchor="m",
         name="cost")
    text(D, 0.6, 5.15, 12.1, 1.5, ["Equal weights, measured vehicles of the primary flow.",
                                   "The fixed references put every context and policy on one common, retrospective scale."],
         size=22, color=INK, after=6, name="explain")


def s10(D):
    D.slide("s10")
    header(D, 10, "Four reference points for choosing a policy",
           src="Selection methods. R0–R4 are fitted on training contexts only; R5 knows the observed outcomes. R1 and R3 "
               "complete the ladder in A3.", annex="A3")
    items = [("R0", "Fixed DTT", "one policy everywhere: the best fixed policy on the training contexts", ["DTT"], NAVY),
             ("R2", "Simple rule", "signal plan, then one fitted demand split for that plan", ["SP", "DTT"], TEAL),
             ("R4", "Regression tree", "predicts time and CO₂ for each policy; picks the lowest predicted cost",
              ["SP", "DTT", "TECO10"], TEAL),
             ("R5", "Hindsight", "the best observed policy in each context: a reference, not a method", ["SP", "DTT", "TECO10"],
              C["grey2"])]
    text(D, 0.6, 1.6, 2.6, 0.35, "inputs, before the episode", size=15, color=C["grey"], name="in_head")
    text(D, 9.8, 1.6, 2.9, 0.35, "policies it can output", size=15, color=C["grey"], align="c", name="out_head")
    for k, (code, name, desc, outs, col) in enumerate(items):
        y = 2.05 + k * 1.15
        pill(D, 0.6, y + 0.18, 2.45, 0.6, "demand · restriction · plan" if code != "R5" else "observed outcomes", C["grey"],
             C["tile"], size=13, bold=False, name=f"in_{code}")
        line(D, 3.1, y + 0.48, 3.6, y + 0.48, C["grey2"], 1.25, arrow=True, name=f"ia_{code}")
        card(D, 3.65, y, 5.85, 0.96, fill=C["white"], line_=col, lw=1.75, name=f"m_{code}")
        text(D, 3.8, y + 0.18, 0.85, 0.6, code, size=20, bold=True, color=C["white"], fill=col,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, align="c", anchor="m", name=f"code_{code}")
        text(D, 4.8, y + 0.05, 4.6, 0.9, [[(name, {"bold": True, "size": 20, "color": NAVY})], [(desc, {"size": 15})]],
             size=18, color=INK, anchor="m", name=f"desc_{code}", spacing=0.9)
        line(D, 9.5, y + 0.48, 10.0, y + 0.48, C["grey2"], 1.25, arrow=True, name=f"oa_{code}")
        for j, pol in enumerate(outs):
            sym(D, pol, 10.4 + j * 0.75, y + 0.48, 0.42, name=f"out_{code}_{pol}")
    text(D, 0.6, 6.68, 12.1, 0.32, "R2 is the simple comparison; R4 is the principal learned selector.", size=16, italic=True,
         color=C["teal_d"], name="note")


def s11(D):
    D.slide("s11")
    header(D, 11, "SP leads at 720, DTT at 1,680; the middle is mixed",
           src="Regime map: policy with the lowest observed normalised cost per context (3 paired seeds averaged).",
           annex="A2")
    grid_frame(D)
    for cid in sorted(WIN):
        q = CTX[cid]["demand"]
        cell(D, cid, prefix="base_")
        cell(D, cid, state="winner", at={720: 1, 1680: 1, 1200: 2}[q], delay=(0 if q == 720 else 500) if q != 1200 else
             (int(cid[1:]) - 9) * 70)
    map_legend(D)
    w = N["winners_by_demand"]
    text(D, 0.6, 6.38, 12.1, 0.4, f"720: SP lowest in 8 of 8   ·   1,680: DTT lowest in 8 of 8", size=18, bold=True,
         color=NAVY, name="summary1", at=1, delay=900)
    text(D, 0.6, 6.38, 12.1, 0.4, f"1,200: TECO10 alone in {w['1200']['TECO10']} · DTT in {w['1200']['DTT']} · SP–TECO10 tie in "
         f"{w['1200']['SP+TECO10']}   ·   six ties in all, all arterial priority", size=18, bold=True, color=NAVY,
         fill=C["bg"], name="summary2", at=2, delay=700)
    for cid in ("D007", "D008", "D015", "D016", "D023", "D024"):
        x, y = cell_xy(cid)
        box(D, x - 0.06, y - 0.06, CW + 0.12, RH + 0.12, line=TEAL, lw=3.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR,
            name=f"hl_{cid}", at=3)


STRIP = {"Balanced": 2.0, "Arterial": 3.45}
AXX = {720: 3.6, 1200: 7.2, 1680: 10.8}
LOWER = {"Balanced": ("D007", "D015", "D023"), "Arterial": ("D008", "D016", "D024")}


def order_change(D, sig, a, b, name, at, color=TEAL, label="order: SP → DTT"):
    y = STRIP[sig] + RH / 2
    x1, x2 = AXX[a] + CW / 2 + 0.15, AXX[b] - CW / 2 - 0.15
    line(D, x1, y, x2, y, color, 2.5, name=f"{name}_line", at=at, eff="wipe_left", dur=600)
    for k, x in enumerate((x1, x2)):
        box(D, x - 0.09, y - 0.09, 0.18, 0.18, fill=color, shape=MSO_SHAPE.OVAL, name=f"{name}_m{k}", at=at)
    text(D, x1 - 0.2, y - 0.5, x2 - x1 + 0.4, 0.36, label, size=17, bold=True, color=color, align="c", name=f"{name}_lab",
         at=at, delay=300)


def s12(D):
    D.slide("s12", transition=("morph", 1000))
    header(D, 12, "Signal timing shifts where the order changes",
           src="Lower restriction. The change lies between two sampled demand levels; the switch point itself is not "
               "observed.", annex="A2")
    for sig, cids in LOWER.items():
        y = STRIP[sig]
        text(D, 0.6, y, 2.0, RH, "Balanced" if sig == "Balanced" else ["Arterial", "priority"], size=21, bold=True,
             color=NAVY, anchor="m", name=f"strip_{sig}")
        line(D, 2.55, y + RH / 2, 12.1, y + RH / 2, "D3D6D0", 1.0, name=f"stripline_{sig}")
        for cid, q in zip(cids, DEM):
            cell(D, cid, x=AXX[q] - CW / 2, y=y, state="winner")
    order_change(D, "Balanced", 720, 1200, "oc_bal", at=1)
    order_change(D, "Arterial", 1200, 1680, "oc_art", at=2)
    ya = 4.85
    line(D, 2.55, ya, 12.1, ya, C["grey2"], 1.5, name="axis")
    for q, x in AXX.items():
        box(D, x - 0.09, ya - 0.09, 0.18, 0.18, fill=NAVY, shape=MSO_SHAPE.OVAL, name=f"tick{q}")
        text(D, x - 0.7, ya + 0.12, 1.4, 0.36, f"{q:,}", size=19, bold=True, color=NAVY, align="c", name=f"ticklab{q}")
    text(D, 2.55, ya + 0.47, 9.55, 0.32, "scheduled demand (veh/h), three sampled levels", size=15, color=C["grey"],
         align="c", name="axis_lab")
    # central-restriction exception (click 2)
    yx = 5.78
    text(D, 0.6, yx - 0.06, 2.0, 0.6, ["Central,", "arterial"], size=16, bold=True, color=C["coral"], name="exc_lab", at=2,
         spacing=0.9)
    x1, x2 = AXX[720] + 0.1, AXX[1200] - 0.1
    line(D, x1, yx + 0.2, x2, yx + 0.2, C["coral"], 2.5, dash=MSO_LINE.DASH, name="exc_line", at=2)
    for k, x in enumerate((x1, x2)):
        box(D, x - 0.09, yx + 0.11, 0.18, 0.18, fill=C["coral"], shape=MSO_SHAPE.OVAL, name=f"exc_m{k}", at=2)
    text(D, x2 + 0.25, yx - 0.02, 4.9, 0.5, "exception: the order changes at 720–1,200", size=17, bold=True,
         color=C["coral"], anchor="m", name="exc_text", at=2)
    text(D, 0.6, 6.45, 12.1, 0.45, "Arterial priority moves the change up in 3 of 4 restriction settings.", size=20,
         bold=True, color=INK, name="takeaway", at=2, delay=400)


def s13(D):
    D.slide("s13")
    header(D, 13, "R2: signal plan first, then one demand split",
           src="R2 fitted on training contexts; the same splits are selected in all 24 folds.", annex="A3")
    text(D, 0.6, 3.13, 1.7, 0.9, ["signal", "plan?"], size=21, bold=True, color=C["white"], fill=TEAL,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, align="c", anchor="m", name="root")
    X0, X1, D0, D1 = 4.0, 12.4, 600, 1800
    def X(q): return X0 + (q - D0) / (D1 - D0) * (X1 - X0)
    spec = (("Balanced", 960, (720, 1200), "observed change: 720–1,200 (4 of 4)", None, 2.4),
            ("Arterial priority", 1440, (1200, 1680), "observed change: 1,200–1,680 (3 of 4)", 1, 4.75))
    for k, (sig, split, (a, b), obs, at, y) in enumerate(spec):
        line(D, 2.3, 3.58, X0 - 0.1, y, TEAL, 2.0, name=f"branch{k}", at=at)
        text(D, 2.4, (y - 0.75) if k == 0 else (y + 0.1), 1.6, 0.62, sig if k == 0 else ["Arterial", "priority"], size=18,
             bold=True, color=NAVY, anchor=("b" if k == 0 else "t"), name=f"blab{k}", at=at, spacing=0.9)
        box(D, X0, y - 0.3, X(split) - X0, 0.6, fill=C["sp_l"], name=f"spband{k}", at=at, eff="wipe_left")
        box(D, X(split), y - 0.3, X1 - X(split), 0.6, fill=C["dtt_l"], name=f"dttband{k}", at=at, eff="wipe_left", delay=200)
        sym(D, "SP", X0 + 0.32, y, 0.32, name=f"bsp{k}", at=at)
        text(D, X0 + 0.55, y - 0.25, 1.6, 0.5, "SP", size=19, bold=True, color=C["sp_d"], anchor="m", name=f"bspl{k}", at=at)
        sym(D, "DTT", X1 - 0.98, y, 0.32, name=f"bdtt{k}", at=at)
        text(D, X1 - 0.74, y - 0.25, 0.75, 0.5, "DTT", size=19, bold=True, color=C["dtt_d"], anchor="m", name=f"bdttl{k}", at=at)
        line(D, X(split), y - 0.48, X(split), y + 0.48, TEAL, 3.0, name=f"split{k}", at=at)
        text(D, X(split) - 1.4, y - 0.88, 2.8, 0.38, f"fitted split {split:,} veh/h", size=18, bold=True, color=C["teal_d"],
             align="c", name=f"splitlab{k}", at=at)
        for q in DEM:
            box(D, X(q) - 0.08, y + 0.36, 0.16, 0.16, fill=NAVY, shape=MSO_SHAPE.OVAL, name=f"pt{k}_{q}", at=at)
            text(D, X(q) - 0.5, y + 0.5, 1.0, 0.3, f"{q:,}", size=15, color=NAVY, align="c", name=f"ptl{k}_{q}", at=at)
        yo = y + 0.98
        line(D, X(a), yo, X(b), yo, C["grey"], 2.0, name=f"obs{k}", at=at)
        for j, x in enumerate((X(a), X(b))):
            line(D, x, yo - 0.1, x, yo + 0.1, C["grey"], 2.0, name=f"obs{k}_t{j}", at=at)
        if k == 0:
            text(D, X(b) + 0.15, yo - 0.2, 4.2, 0.4, obs, size=16, color=C["grey"], name=f"obslab{k}", at=at)
        else:
            text(D, X(a) + 0.05, yo + 0.1, 4.4, 0.36, obs, size=16, color=C["grey"], name=f"obslab{k}", at=at)
    yo = 4.75 + 0.98
    line(D, X(720), yo, X(1200) - 0.05, yo, C["coral"], 2.0, dash=MSO_LINE.DASH, name="exc", at=1)
    text(D, X(720) - 0.1, yo + 0.1, 3.45, 0.36, "central restriction: 720–1,200", size=16, bold=True, color=C["coral"],
         name="exc_lab", at=1)
    text(D, 0.6, 6.5, 12.1, 0.42, "SP below the split, DTT above it. No tested demand level equals either fitted split.",
         size=18, color=INK, name="caveat")


def s14(D):
    D.slide("s14")
    header(D, 14, "Within-grid test: one context out, 23 to fit",
           src="Leave-one-context-out, 24 folds. The held-out combination is new, but its demand, restriction and signal "
               "plan each remain in training.")
    grid_frame(D)
    hx, hy = cell_xy("D009")
    ty = 5.82
    box(D, hx - 0.05, hy - 0.05, CW + 0.1, RH + 0.1, line=TEAL, lw=2.0, dash=MSO_LINE.DASH,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR, name="slot_D009")
    box(D, GX0 - 0.12, ty - 0.1, CW + 0.24, RH + 0.2, fill=C["paper2"], line=C["coral"], lw=1.5,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12, name="test_region")
    text(D, 0.6, ty + 0.25, 1.7, 0.5, "test", size=20, bold=True, color=C["coral"], align="r", name="test_lab")
    for cid in sorted(WIN):
        if cid == "D009":
            cell(D, cid, dots=True, move=(1, 0.0, ty - hy, 1000))
        else:
            cell(D, cid)
    text(D, 4.05, ty + 0.05, 4.2, 0.9, [[("23 fit", {"bold": True, "color": TEAL}), (" + ", {}),
                                        ("1 test", {"bold": True, "color": C["coral"]})],
                                       [("D009 moves with its 3 paired replications", {"size": 16, "color": C["grey"]})]],
         size=28, color=INK, name="count", at=1, delay=800)
    text(D, 8.35, ty + 0.05, 4.4, 0.9, [[("repeated for all 24 contexts", {"bold": True})],
                                       [("a new combination, not a new regime", {"size": 16, "color": C["grey"]})]],
         size=20, color=NAVY, name="repeat", at=1, delay=1200)


def s15(D):
    D.slide("s15")
    header(D, 15, "Your turn: which policy would you activate?",
           src="Observed normalised costs, averaged over the three paired replications (archived run table). Model-predicted "
               "costs are not shown.")
    c = CTX["D009"]["cost"]
    card(D, 0.6, 1.62, 3.55, 4.95, name="ctx_card")
    text(D, 0.85, 1.75, 3.2, 0.36, "Context D009", size=18, bold=True, color=C["grey"], name="ctx_id")
    for k, (a, b) in enumerate((("1,200 veh/h", "scheduled demand"), ("no restriction", "restriction"),
                                ("balanced", "signal plan"))):
        text(D, 0.85, 2.25 + k * 0.95, 3.2, 0.9, [[(a, {"bold": True, "size": 26, "color": NAVY})], [(b, {"size": 16, "color": C["grey"]})]],
             size=22, name=f"ctx_f{k}")
    text(D, 0.85, 5.3, 3.2, 1.1, "Pause: pick one.", size=21, italic=True, bold=True, color=C["teal_d"],
         name="prompt")
    rows = {"SP": 2.05, "DTT": 3.35, "TECO10": 4.65}
    X0, SC = 7.0, 3.7
    for pol, y in rows.items():
        sym(D, pol, 4.7, y + 0.3, 0.48, name=f"rsym_{pol}")
        text(D, 5.05, y + 0.05, 1.5, 0.5, pol, size=22, bold=True, color=POLCOL_D[pol], anchor="m", name=f"rlab_{pol}")
    # click 1: eligible sets and where each landed
    vbracket(D, 4.35, rows["SP"] + 0.1, rows["DTT"] + 0.5, TEAL, "r2set", at=1, tick=0.12)
    vbracket(D, 4.2, rows["SP"] + 0.1, rows["TECO10"] + 0.5, C["grey2"], "r4set", at=1, tick=0.12)
    box(D, 4.38, rows["DTT"] - 0.08, 2.2, 0.76, line=TEAL, lw=2.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3,
        name="landed_ring", at=1)
    text(D, 4.38, rows["DTT"] + 0.7, 2.4, 0.55, [[("R2 → DTT", {"bold": True, "color": C["teal_d"]})],
                                                 [("R4 → DTT", {"bold": True, "color": C["teal_d"]})]], size=15,
         name="landed_lab", at=1, spacing=0.85)
    text(D, 4.4, 6.08, 8.35, 0.42, [[("R2 can output SP or DTT", {"bold": True, "color": TEAL}), ("   ·   ", {}),
                                     ("R4 can output SP, DTT or TECO10", {"bold": True, "color": C["grey"]})]], size=17,
         color=INK, name="sets_lab", at=1)
    # click 2: observed costs on one axis
    line(D, X0, 1.95, X0, 5.55, C["grey2"], 1.25, name="bar_axis", at=2)
    for k, v in enumerate((0, 0.5, 1.0)):
        text(D, X0 + v * SC - 0.4, 5.58, 0.8, 0.3, f"{v:g}", size=13, color=C["grey"], align="c", name=f"bt{k}", at=2)
    text(D, X0, 5.82, 4.5, 0.3, "observed normalised cost (lower is better)", size=13, color=C["grey"], name="bar_title", at=2)
    for pol, y in rows.items():
        v = c[pol]
        box(D, X0, y + 0.08, v * SC, 0.5, fill=POLCOL[pol], name=f"bar_{pol}", at=2, eff="wipe_left", dur=700)
        text(D, X0 + v * SC + 0.12, y + 0.05, 1.4, 0.56, f5(v), size=22, bold=True, color=INK, anchor="m",
             name=f"barval_{pol}", at=2, delay=400)
    # click 3: true-scale bracket for the regret
    xb, xd = X0 + c["TECO10"] * SC, X0 + c["DTT"] * SC
    line(D, xb, 3.2, xb, 5.3, C["coral"], 1.25, dash=MSO_LINE.DASH, name="best_line", at=3)
    hbracket(D, xb, xd, rows["DTT"] - 0.05, C["coral"], "gap", at=3, tick=0.13, lw=2.5)
    gap = c["DTT"] - c["TECO10"]
    line(D, xd + 0.02, rows["DTT"] - 0.07, xd + 0.55, rows["DTT"] - 0.42, C["coral"], 1.25, name="gap_leader", at=3)
    pill(D, xd + 0.55, rows["DTT"] - 0.66, 2.45, 0.44, f"regret {gap:.5f}", C["white"], C["coral"], size=17, name="gap_val",
         at=3)
    text(D, xd + 0.12, rows["DTT"] + 0.64, 3.0, 0.32, f"{f5(c['DTT'])} − {f5(c['TECO10'])} = {gap:.5f}", size=15,
         color=C["coral"], name="gap_formula", at=3)


def s16(D):
    D.slide("s16")
    header(D, 16, "A selector recovers 79.9% of the decision headroom",
           src="Mean regret over the 24 held-out contexts (normalised cost units). R2 gives the same value as R4. Physical "
               "means per measured primary-flow vehicle.", annex="A3")
    base, top = 6.0, 1.95
    SC = (base - top) / 0.034
    for v in (0, 0.01, 0.02, 0.03):
        y = base - v * SC
        line(D, 1.3, y, 7.2, y, C["rule"] if v else C["grey2"], 1.0 if v else 1.5, name=f"g{v}")
        text(D, 0.5, y - 0.17, 0.72, 0.34, f"{v:.2f}" if v else "0", size=14, color=C["grey"], align="r", name=f"gl{v}")
    text(D, 0.5, 1.55, 4.0, 0.3, "mean regret", size=14, color=C["grey"], name="ylab")
    vals = [("R0", "Fixed DTT", L["R0"]["mean"], C["dtt"], None), ("R4", "Selector R4", L["R4"]["mean"], TEAL, 1),
            ("R5", "Hindsight R5", 0.0, C["grey2"], 1)]
    xs = [1.65, 3.55, 5.45]
    for (code, lab, v, col, at), x in zip(vals, xs):
        if v > 0:
            box(D, x, base - v * SC, 1.35, v * SC, fill=col, name=f"vbar_{code}", at=at, eff="wipe_up", dur=800)
        text(D, x - 0.3, base - v * SC - 0.55, 1.95, 0.5, f5(v) if v else "0", size=24, bold=True, color=INK, align="c",
             name=f"vval_{code}", at=at, delay=(500 if at else 0))
        text(D, x - 0.35, base + 0.08, 2.05, 0.4, lab, size=18, bold=True, color=NAVY, align="c", name=f"vlab_{code}", at=at)
    y_dtt, y_sel = base - L["R0"]["mean"] * SC, base - L["R4"]["mean"] * SC
    line(D, xs[0] + 1.35, y_dtt, xs[1] + 1.62, y_dtt, TEAL, 1.25, dash=MSO_LINE.DASH, name="guide", at=2)
    vbracket(D, xs[1] + 1.62, y_dtt, y_sel, TEAL, "rec", at=2, tick=0.14, lw=2.5)
    pill(D, xs[1] + 1.75, (y_dtt + y_sel) / 2 - 0.42, 1.65, 0.84, [f5(L['R0']['mean']), "→ " + f5(L['R4']['mean'])],
         C["white"], TEAL, size=14, name="rec_val", at=2)
    text(D, 7.75, 1.75, 5.0, 1.05, f"{L['R4']['captured']:.1f}%", size=62, bold=True, font=HEAD, color=TEAL, name="pct", at=2)
    text(D, 7.75, 2.8, 5.0, 0.45, "of decision headroom recovered", size=23, bold=True, color=NAVY, name="pct_lab", at=2)
    text(D, 7.75, 3.28, 5.0, 0.4, f"({f5(L['R0']['mean'])} − {f5(L['R4']['mean'])}) / {f5(L['R0']['mean'])}", size=16,
         color=C["grey"], name="formula", at=2)
    text(D, 7.75, 3.72, 5.0, 0.45, [[(f"{L['R4']['lowest']} / 24", {"bold": True, "color": NAVY}),
                                     ("  lowest-cost choices", {})]], size=21, color=INK, name="hits", at=2)
    card(D, 7.75, 4.4, 4.98, 2.35, fill=C["white"], name="phys_card")
    text(D, 7.95, 4.48, 4.6, 0.35, "per measured vehicle, vs fixed DTT", size=15, bold=True, color=C["grey"], name="phys_head")
    for k, (v, u, p) in enumerate(((f"−{PH['d_time']:.2f} s", "journey time", f"−{PH['d_time_pct']:.2f}%"),
                                   (f"−{PH['d_co2']:.2f} g", "tailpipe CO₂", f"−{PH['d_co2_pct']:.2f}%"))):
        y = 4.88 + k * 0.9
        text(D, 7.95, y, 2.3, 0.8, v, size=30, bold=True, font=HEAD, color=TEAL, anchor="m", name=f"pv{k}")
        text(D, 10.25, y, 2.4, 0.8, [[(u, {"bold": True, "color": NAVY})], [(f"{p} (relative change)", {"size": 14, "color": C["grey"]})]],
             size=18, anchor="m", name=f"pu{k}")


def s17(D):
    D.slide("s17")
    header(D, 17, "The physical gain is real and modest",
           src="Means per measured primary-flow vehicle (requested 600–2,400 s, followed to arrival) over the 24 held-out "
               "contexts. Bars start at zero.", annex="A1")
    panels = [("Mean journey time", f"−{PH['d_time']:.2f} s", f"−{PH['d_time_pct']:.2f}%", PH["dtt_time"], PH["sel_time"],
               PH["hb_time"], " s"),
              ("Mean tailpipe CO₂", f"−{PH['d_co2']:.2f} g", f"−{PH['d_co2_pct']:.2f}%", PH["dtt_co2"], PH["sel_co2"],
               PH["hb_co2"], " g")]
    for k, (t, d, pct, a, b, hb, u) in enumerate(panels):
        x = 0.6 + k * 6.2
        card(D, x, 1.62, 5.93, 5.15, name=f"pc{k}")
        text(D, x + 0.35, 1.8, 5.2, 0.45, t, size=23, bold=True, color=NAVY, name=f"pt{k}")
        text(D, x + 0.35, 2.32, 3.3, 1.0, d, size=52, bold=True, font=HEAD, color=TEAL, name=f"pd{k}")
        text(D, x + 3.7, 2.45, 2.0, 0.75, [[(pct, {"bold": True, "size": 28})], [("relative change", {"size": 14, "color": C["grey"]})]],
             size=24, color=C["teal_d"], name=f"pp{k}")
        bw = 3.45
        for j, (lab, v, col) in enumerate((("Fixed DTT", a, C["dtt"]), ("Selector R4", b, TEAL), ("Hindsight", hb, C["grey2"]))):
            y = 3.7 + j * 0.82
            text(D, x + 0.35, y, 1.6, 0.5, lab, size=18, bold=True, color=INK, anchor="m", name=f"pbl{k}{j}")
            box(D, x + 2.0, y + 0.07, v / a * bw, 0.38, fill=col, name=f"pb{k}{j}")
            text(D, x + 2.0 + v / a * bw - 1.8, y, 1.7, 0.52, f"{v:,.2f}{u}", size=17, bold=True, color=C["white"],
                 align="r", anchor="m", name=f"pbv{k}{j}")
        text(D, x + 0.35, 6.2, 5.3, 0.4, "group means rounded; the difference is computed before rounding", size=13,
             color=C["grey2"], name=f"pnote{k}")


def s18(D):
    D.slide("s18")
    header(D, 18, "Two splits match the tree’s decision cost",
           src="Leave-one-context-out. Lowest-cost choices count observed ties as lowest cost.", annex="A3")
    for k, (code, title) in enumerate((("R2", "Simple rule"), ("R4", "Regression tree, depth 3"))):
        x = 0.6 + k * 6.25
        card(D, x, 1.62, 5.88, 2.55, name=f"mc{k}")
        text(D, x + 0.3, 1.78, 0.9, 0.55, code, size=22, bold=True, color=C["white"], fill=TEAL,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, align="c", anchor="m", name=f"mcode{k}")
        text(D, x + 1.35, 1.78, 4.4, 0.55, title, size=22, bold=True, color=NAVY, anchor="m", name=f"mt{k}")
    # R2 mini branching
    x = 0.9
    pill(D, x, 2.75, 1.5, 0.5, "plan?", C["white"], TEAL, size=16, name="r2root")
    for j, (lab, sp) in enumerate((("balanced", "960"), ("arterial", "1,440"))):
        y = 2.5 + j * 0.75
        line(D, x + 1.5, 3.0, x + 1.95, y + 0.25, TEAL, 1.5, name=f"r2b{j}")
        text(D, x + 2.0, y, 3.4, 0.5, [[(lab + ": split ", {}), (sp, {"bold": True}), (" veh/h", {})]], size=17, color=INK,
             anchor="m", name=f"r2s{j}")
    text(D, 0.9, 3.65, 3.0, 0.4, "outputs", size=15, color=C["grey"], name="r2out_lab")
    for j, pol in enumerate(("SP", "DTT")):
        sym(D, pol, 2.0 + j * 0.6, 3.85, 0.36, name=f"r2o_{pol}")
    # R4 mini tree
    x = 7.15
    pill(D, x, 2.6, 2.3, 0.5, "features", C["grey"], C["tile"], size=15, bold=False, name="r4in")
    line(D, x + 2.3, 2.85, x + 2.75, 2.85, C["grey2"], 1.25, arrow=True, name="r4a")
    text(D, x + 2.8, 2.45, 2.65, 0.85, "predicted time and CO₂ per policy", size=16, color=INK, anchor="m", name="r4pred")
    text(D, 7.15, 3.65, 3.0, 0.4, "outputs", size=15, color=C["grey"], name="r4out_lab")
    for j, pol in enumerate(("SP", "DTT", "TECO10")):
        sym(D, pol, 8.3 + j * 0.6, 3.85, 0.36, name=f"r4o_{pol}")
    # click 1: equal observed costs and lowest-cost choices (kept apart)
    pill(D, 2.6, 4.38, 8.13, 0.56, f"same observed cost in {N['R2_R4_equal_cost_contexts']} / 24 contexts", C["teal_d"],
         C["teal_l"], size=21, name="equal_cost", at=1)
    for k, code in enumerate(("R2", "R4")):
        text(D, 0.6 + k * 6.25, 5.05, 5.88, 0.5, [[(f"{L[code]['lowest']} / 24", {"bold": True, "size": 26}),
                                                  ("  lowest-cost choices", {"size": 18, "color": C["grey"]})]],
             size=22, color=INK, align="c", anchor="m", name=f"low_{code}", at=1, delay=400)
    # click 2: name differences and misses
    diffs = ", ".join(sorted(N["R2_R4_name_differences"]))
    miss = ", ".join(sorted(N["R4_misses"]))
    text(D, 0.6, 5.75, 12.1, 0.95, [[("Different names, same cost, in 3 ties ", {"bold": True}),
                                     (f"({diffs}): R2 → SP, R4 → TECO10.", {})],
                                    [(f"Both miss {miss}, where TECO10 alone is lowest.", {"color": C["grey"]})]],
         size=18, color=NAVY, align="c", after=3, name="namediff", at=2)


def s19(D):
    D.slide("s19")
    header(D, 19, "A harder test: hold out a whole demand level",
           src="Demand-level transfer: fit on two demand levels, choose for every context of the third (three folds).")
    grid_frame(D, skip_rows=(1680,))
    y3 = GY0 + 2 * (RH + RG)
    ty = 5.82
    dy = ty - y3
    box(D, GX0 - 0.06, y3 - 0.05, 8 * CW + 7 * CG + 0.12, RH + 0.1, line=TEAL, lw=2.0, dash=MSO_LINE.DASH,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1, name="slot_row")
    box(D, GX0 - 0.12, ty - 0.1, 8 * CW + 7 * CG + 0.24, RH + 0.2, fill=C["paper2"], line=C["coral"], lw=1.5,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1, name="test_region")
    text(D, 0.6, ty + 0.62, 1.8, 0.36, "test", size=18, bold=True, color=C["coral"], name="test_lab")
    for cid in sorted(WIN):
        if CTX[cid]["demand"] == 1680:
            cell(D, cid, prefix="ho_", move=(1, 0.0, dy, 1000))
        else:
            cell(D, cid, prefix="tr_")
    text(D, 0.6, y3 + 0.2, 1.8, 0.6, [[("1,680", {"bold": True, "size": 24}), (" veh/h", {"size": 17})]], size=22,
         color=C["coral"], name="rowlab_moving", move=(1, 0.0, dy, 1000))
    text(D, GX0, y3 + 0.15, 8 * CW + 7 * CG, 0.7, [[("16 fit", {"bold": True, "color": TEAL}), (" + ", {}),
                                                   ("8 test", {"bold": True, "color": C["coral"]}),
                                                   ("   ·   trained on 720 and 1,200 veh/h only", {"size": 20, "color": C["grey"]})]],
         size=28, color=INK, align="c", anchor="m", name="count", at=1, delay=900)


def hbars(D, rows, vmax, ticks, X0=5.35, X1=11.4, y0=1.85, step=1.25):
    SC = (X1 - X0) / vmax
    yb = y0 + len(rows) * step - 0.15
    for t in ticks:
        x = X0 + t * SC
        text(D, x - 0.45, yb + 0.05, 0.9, 0.3, f"{t:g}", size=14, color=C["grey"], align="c", name=f"ht{t}")
        if t:
            line(D, x, y0 - 0.1, x, yb, C["rule"], 0.75, name=f"hg{t}")
    line(D, X0, y0 - 0.1, X0, yb, C["grey2"], 1.5, name="haxis")
    text(D, X0, yb + 0.36, X1 - X0, 0.3, "mean regret (normalised cost units)", size=14, color=C["grey"], align="c",
         name="hax_lab")
    for k, (lab, desc, v, col, at) in enumerate(rows):
        y = y0 + k * step
        text(D, 0.6, y, 4.65, 1.05, [[(lab, {"bold": True, "color": NAVY})], [(desc, {"size": 16, "color": C["grey"]})]],
             size=21, name=f"hl{k}", at=at, spacing=0.92)
        if v > 0:
            box(D, X0, y + 0.12, v * SC, 0.62, fill=col, name=f"hb{k}", at=at, eff="wipe_left", dur=800)
        text(D, X0 + v * SC + 0.15, y + 0.1, 1.6, 0.66, f5(v) if v else "0", size=27, bold=True, color=INK, anchor="m",
             name=f"hv{k}", at=at, delay=(500 if at else 0))


def s20(D):
    D.slide("s20")
    header(D, 20, "At an unseen 1,680 veh/h, the tree loses to fixed DTT",
           src="1,680 veh/h fold: 8 held-out contexts. Comparators are defined exactly as labelled.", annex="A4")
    text(D, 0.6, 1.5, 12.1, 0.42, [[("Trained on 720 and 1,200 veh/h", {"bold": True, "color": TEAL}),
                                    ("  ·  tested on the 8 contexts at 1,680 veh/h", {})]], size=20, color=INK, name="sub")
    f = LODO["1680"]
    hbars(D, [("Named fixed DTT", "best fixed policy on the full benchmark", f["dtt"], C["dtt"], None),
              ("Tree selector R4", "fitted on 720 and 1,200 veh/h", f["tree"], TEAL, 1),
              (f"Fixed {f['fold_sbs']}", "best fixed policy on the two training levels", f["fold_sbs_regret"], C["teco"], 2)],
          vmax=0.6, ticks=(0, 0.2, 0.4, 0.6), y0=2.2, step=1.15)
    text(D, 0.6, 6.38, 12.1, 0.5, [[("DTT is lowest in all 8 test contexts. ", {"bold": True}),
                                   (f"Beyond the demand it has seen, R4 picks TECO10 in {f['n_teco10']} of 8.", {})]],
         size=19, color=INK, name="takeaway", at=1, delay=600)


def s21(D):
    D.slide("s21")
    header(D, 21, "Pooled over three demand holdouts",
           src="Mean over 24 held-out contexts in three folds (720, 1,200 and 1,680 veh/h held out in turn). Per-fold "
               "values in A4.", annex="A4")
    hbars(D, [("Named fixed DTT", "best on the full benchmark", LODOP["dtt"], C["dtt"], None),
              ("Tree selector R4", "fitted without the held-out level", LODOP["tree"], TEAL, None),
              ("Fold-fitted fixed policy", "best on each fold’s training levels", LODOP["fold_sbs"], C["grey2"], None)],
          vmax=0.25, ticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25), y0=1.75, step=1.12)
    for k, (a, b) in enumerate((("Named fixed DTT", "chosen with the whole benchmark in view: a retrospective reference"),
                                ("Fold-fitted fixed policy", "chosen from the training levels only: DTT, DTT, TECO10"))):
        x = 0.6 + k * 6.25
        card(D, x, 5.72, 5.88, 1.18, fill=C["white"], name=f"def{k}")
        text(D, x + 0.25, 5.78, 5.4, 1.05, [[(a, {"bold": True, "color": NAVY})], [(b, {"size": 17})]], size=19, color=INK,
             name=f"deftxt{k}", spacing=0.92)


def s22(D):
    D.slide("s22")
    header(D, 22, "What the evidence covers, and what comes next",
           src="Scope of the evaluation. Validation levels: 144 runs with new seeds, selectors frozen beforehand. The "
               "fallback and the new-network evaluation are proposals.", annex="A6")
    X0, X1, QM = 1.4, 12.4, 2400
    def X(q): return X0 + q / QM * (X1 - X0)
    y = 3.75
    line(D, X0, y, X1, y, C["grey2"], 1.5, arrow=True, name="axis")
    for q in (0, 600, 1800, 2400):
        text(D, X(q) - 0.45, y + 0.14, 0.9, 0.3, f"{q:,}", size=13, color=C["grey2"], align="c", name=f"tk{q}")
    text(D, X0, y + 0.85, X1 - X0, 0.32, [[("teal: levels used to fit", {"color": TEAL, "bold": True}),
                                           ("   ·   ", {}), ("coral: validation levels, 144 new runs", {"color": C["coral"], "bold": True}),
                                           ("   ·   demand on this network (veh/h)", {})]], size=15, color=C["grey"], align="c",
         name="axlab")
    text(D, X(720), 2.25, X(1680) - X(720), 0.8, [[("three levels to fit, two to validate", {"bold": True})],
                                                  [("frozen selectors held up at 1,080 and 1,320", {"size": 15})]], size=19,
         color=C["white"], fill=TEAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, align="c", anchor="m",
         name="tested_band")
    for nm, a, b in (("below", 0, 720), ("above", 1680, 2400)):
        pill(D, X(a) + 0.08, 2.4, X(b) - X(a) - 0.16, 0.5, "not tested", C["grey"], C["tile"], size=17, bold=False,
             name=f"nt_{nm}")
    for q in DEM:
        line(D, X(q), 3.05, X(q), y - 0.18, TEAL, 1.25, dash=MSO_LINE.DASH, name=f"tl{q}")
        box(D, X(q) - 0.17, y - 0.17, 0.34, 0.34, fill=TEAL, shape=MSO_SHAPE.OVAL, name=f"pt{q}")
        text(D, X(q) - 0.6, y + 0.42, 1.2, 0.38, f"{q:,}", size=19, bold=True, color=NAVY, align="c", name=f"ql{q}")
    for q in (1080, 1320):
        box(D, X(q) - 0.13, y - 0.13, 0.26, 0.26, fill=C["coral"], shape=MSO_SHAPE.OVAL, name=f"pv{q}")
        text(D, X(q) - 0.5, y - 0.56, 1.0, 0.34, f"{q:,}", size=16, bold=True, color=C["coral"], align="c", name=f"qv{q}")
    for k, (t, b, col, fill) in enumerate((
            ("Outside the tested range", "test a fallback to a fixed reference policy", C["dtt_d"], C["dtt_l"]),
            ("Another network", "re-run the procedure: contexts, score, regret, held-out tests", NAVY, C["tile"]),
            ("Re-estimate there", "switch intervals, splits, the size of the gain, the strong fixed policy", NAVY, C["tile"]))):
        x = 0.6 + k * 4.13
        card(D, x, 5.25, 3.9, 1.55, fill=fill, line_=(C["dtt"] if k == 0 else C["rule"]), name=f"next{k}")
        text(D, x + 0.22, 5.33, 3.5, 1.4, [[(t, {"bold": True, "color": col})], [(b, {"size": 16, "color": INK})]], size=19,
             name=f"nexttxt{k}", spacing=0.92)


def s23(D):
    D.slide("s23")
    header(D, 23, "The preferred policy depends on the regime",
           src="Scope: one synthetic signalised network, one primary O–D pair, three demand levels to fit and two to "
               "validate, three paired seeds each.")
    finds = [("Regimes", "SP at 720 veh/h, DTT at 1,680 veh/h, a mixed middle level; signal timing moves the change."),
             ("Decision value", "two splits recover 79.9% of the headroom; frozen, they still beat fixed DTT at two new demands."),
             ("Transfer limit", "at an unseen 1,680 veh/h, the tree lost to fixed DTT (0.14856 against 0).")]
    for k, (a, b) in enumerate(finds):
        y = 1.75 + k * 1.42
        stop(D, 0.95, y + 0.42, 0.62, k + 1, f"fnum{k}", size=20)
        text(D, 1.45, y, 5.95, 1.3, [[(a, {"bold": True, "color": TEAL, "size": 23})], [(b, {})]], size=20, color=INK,
             name=f"find{k}", spacing=0.95)
    network(D, cols=[8.75, 9.85, 10.95, 12.05], rows=[2.35, 3.55, 4.75], ox=7.95, dx_=12.75, jsz=0.2, lw=1.75, node=0.42)
    sym(D, "SP", 8.55, 1.75, 0.3, name="end_sp")
    text(D, 8.8, 1.57, 3.8, 0.36, "720 veh/h → SP", size=17, bold=True, color=C["sp_d"], name="end_sp_lab")
    sym(D, "DTT", 8.55, 5.38, 0.3, name="end_dtt")
    text(D, 8.8, 5.2, 3.8, 0.36, "1,680 veh/h → DTT", size=17, bold=True, color=C["dtt_d"], name="end_dtt_lab")
    text(D, 0.6, 6.25, 12.1, 0.55, "Test the next regime before trusting a selector there.", size=24, italic=True, bold=True,
         font=HEAD, color=NAVY, name="close")


def s24(D):
    D.slide("s24", transition=("morph", 1000))
    line(D, 0.95, 4.25, 12.4, 4.25, TEAL, 3.0, name="!!od")
    for lab, x in (("O", 0.95), ("D", 12.4)):
        text(D, x - 0.25, 4.0, 0.5, 0.5, lab, size=17, bold=True, color=C["white"], fill=TEAL, shape=MSO_SHAPE.OVAL,
             align="c", anchor="m", name=f"!!{lab}")
    for k in range(4):
        x = 3.35 + k * 2.25
        box(D, x - 0.13, 4.12, 0.26, 0.26, fill=C["bg"], line=NAVY, lw=1.5, shape=MSO_SHAPE.OVAL, name=f"j24_{k}")
    text(D, 0.6, 1.45, 12.13, 2.4, "Thank you for your attention", size=58, bold=True, font=HEAD, color=NAVY, align="c",
         anchor="m", name="thanks")
    text(D, 0.6, 4.6, 12.13, 0.45, "Mohamed Yessine Naifar  ·  Ahmed Frikha  ·  Nadir Farhi", size=20, color=INK, align="c",
         name="names")
    box(D, 0, 5.38, 13.333, 1.42, fill=C["white"], name="logo_band")
    line(D, 0, 5.38, 13.333, 5.38, C["rule"], 1.0, name="logo_rule")
    logos_row(D, 5.62, h_scale=0.9, x0=1.0, x1=12.33)
    text(D, 0.6, 7.0, 1.6, 0.34, "Questions:", size=13, color=C["grey"], anchor="m", name="qa_lab")
    for j in range(6):
        c = f"A{j+1}"
        t = pill(D, 1.75 + j * 0.62, 7.0, 0.54, 0.34, c, TEAL, C["teal_l"], size=13, name=f"nav_{c}")
        D.link(t, c)
    number(D, "s24")


# ------------------------------------------------------------------ annexes
ANNEX_TITLE = {"A1": "Paired design and cohort", "A2": "Regime map and uncertainty", "A3": "All six selection methods",
               "A4": "Demand holdouts and baselines", "A5": "Weights and emission estimator",
               "A6": "Intermediate-demand validation"}


def aheader(D, code, question):
    text(D, 0.6, 0.29, 6.0, 0.32, [[("ANNEX  ", {"bold": True, "color": TEAL}), ("QUESTION SLIDES", {"bold": True, "color": C["grey"]})]],
         size=13, name="chap_label")
    for j in range(6):
        c = f"A{j+1}"
        t = pill(D, 9.18 + j * 0.6, 0.26, 0.52, 0.34, c, (C["white"] if c == code else TEAL), (TEAL if c == code else C["teal_l"]),
                 size=13, name=f"nav_{c}")
        if c != code:
            D.link(t, c)
    text(D, 0.6, 0.62, 12.1, 0.8, f"{code} · {ANNEX_TITLE[code]}", size=34, bold=True, font=HEAD, color=NAVY, anchor="m",
         name="title")
    text(D, 0.6, 1.42, 12.1, 0.45, f"“{question}”", size=20, italic=True, color=C["teal_d"], name="question")
    b = pill(D, 0.6, 6.98, 1.5, 0.36, "‹  back", TEAL, C["teal_l"], size=14, name="link_back")
    D.link(b, "LAST")
    c = pill(D, 2.2, 6.98, 2.0, 0.36, "closing 24  ›", TEAL, C["teal_l"], size=14, name="link_closing")
    D.link(c, "s24")
    number(D, code)


def tiles(D, items, y0=1.98, cols=3, w=3.95, h=2.3, gap=0.14, size=17):
    for k, (a, b) in enumerate(items):
        x = 0.6 + (k % cols) * (w + gap)
        y = y0 + (k // cols) * (h + gap)
        card(D, x, y, w, h, name=f"tile{k}")
        text(D, x + 0.22, y + 0.14, w - 0.4, 0.42, a, size=19, bold=True, color=C["teal_d"], name=f"tt{k}")
        text(D, x + 0.22, y + 0.6, w - 0.4, h - 0.68, b, size=size, color=INK, name=f"tb{k}")


def a1(D):
    D.slide("A1", hidden=True)
    aheader(D, "A1", "Is the comparison between the policies fair?")
    tiles(D, [("Identical conditions", "Same network, demand manifest, signal plan, fleet and catalogue of 29 legal routes "
               "for every configuration."),
              ("Paired seeds", "Seeds 8101–8103 give the same exogenous traffic in every configuration; routing can change "
               "realised movements and entry delays."),
              ("All runs kept", "432 of 432 runs completed and retained; none missing, discarded or rerun."),
              ("Measured cohort", "Primary-flow vehicles requested 600–2,400 s, followed to arrival. Journey time includes "
               "entry delay; CO₂ is in-network tailpipe."),
              ("Observation timing", "DTT and TECO estimates use the last complete 60-s interval: no future information."),
              ("Routing behaviour", "Demand scheduled, restriction announced, plan known; one route at departure, no en-route "
               "rerouting, full compliance.")])


def a2(D):
    D.slide("A2", hidden=True)
    aheader(D, "A2", "How sure are you about where the preference switches?")
    cw, ch, x0, y0, g = 0.58, 0.62, 1.4, 2.4, 0.04
    for k, r in enumerate(RES):
        text(D, x0 + 2 * k * (cw + g), 2.02, 2 * cw + g, 0.32, RES_LAB[r] if r != "None" else "None", size=14, bold=True,
             color=NAVY, align="c", name=f"mr{r}")
    for qi, q in enumerate(DEM):
        text(D, 0.55, y0 + qi * (ch + 0.06) + 0.13, 0.8, 0.36, f"{q:,}", size=16, bold=True, color=NAVY, name=f"mq{q}")
        for r in RES:
            for s in SIG:
                cid = ctx_id(q, r, s)
                i = (int(cid[1:]) - 1) % 8
                x, y = x0 + i * (cw + g), y0 + qi * (ch + 0.06)
                pol = WIN[cid][0]
                box(D, x, y, cw, ch, fill=POLCOL_L[pol], line=POLCOL[pol], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15,
                    name=f"mc_{cid}")
                sym(D, pol, x + cw / 2, y + ch / 2, 0.26, name=f"ms_{cid}")
                if cid in TIES:
                    sym(D, "TECO10", x + cw - 0.11, y + 0.11, 0.16, outline=C["white"], name=f"mt_{cid}")
                if not MARG[cid]["resolved"]:
                    box(D, x - 0.03, y - 0.03, cw + 0.06, ch + 0.06, line=C["coral"], lw=1.75, dash=MSO_LINE.DASH,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, name=f"mu_{cid}")
    for i in range(8):
        text(D, x0 + i * (cw + g), y0 + 3 * (ch + 0.06), cw, 0.28, "Bal." if i % 2 == 0 else "Art.", size=12,
             color=C["grey"], align="c", name=f"msig{i}")
    X0, X1 = 7.85, 12.45
    def X(q): return X0 + (q - 720) / 960 * (X1 - X0)
    text(D, 6.55, 2.0, 6.2, 0.32, "Observed SP → DTT change interval", size=16, bold=True, color=NAVY, name="bt")
    k = 0
    for r in RES:
        for s in SIG:
            b = N["brackets"][f"{s}|{r}"]
            y = 2.45 + k * 0.4
            text(D, 6.3, y - 0.04, 1.45, 0.32, f"{RES_LAB[r].split()[0] if r != 'None' else 'None'} · {s[:3]}.", size=13,
                 color=INK, align="r", name=f"bl{k}")
            line(D, X0, y + 0.13, X1, y + 0.13, C["rule"], 0.75, name=f"bg{k}")
            a_, b_ = b["bracket"]
            res = b["endpoints_resolved"]
            box(D, X(a_), y + 0.02, X(b_) - X(a_), 0.22, fill=(TEAL if res else C["teal_l"]), line=(None if res else C["coral"]),
                lw=1.5, dash=(None if res else MSO_LINE.DASH), name=f"bb{k}")
            k += 1
    for q in DEM:
        line(D, X(q), 2.38, X(q), 5.65, C["rule"], 0.75, dash=MSO_LINE.DASH, name=f"bql{q}")
        text(D, X(q) - 0.4, 5.7, 0.8, 0.3, f"{q:,}", size=13, color=C["grey"], align="c", name=f"bq{q}")
    text(D, 0.6, 5.05, 5.6, 1.85, [f"Ties: SP = TECO10 in {len(TIES)} contexts ({', '.join(sorted(TIES))}), all arterial priority.",
                                   "Dashed outline: |SP–DTT margin| ≤ 2 SE over 3 paired seeds (D005, D014); a descriptive "
                                   "rule, not a significance test."], size=16, color=INK, after=4, name="notes_l")
    text(D, 6.55, 6.08, 6.2, 0.85, f"8 intervals, each 480 veh/h wide; {N['n_brackets_fully_resolved']} of 8 resolved at both "
         "ends. The 2 central-restriction intervals (dashed) have one unresolved end.", size=16, color=INK, name="notes_r")


def a3(D):
    D.slide("A3", hidden=True)
    aheader(D, "A3", "If two splits are enough, why fit a tree at all?")
    from pptx.util import Pt
    from pptlib import rgb
    rows = [["Method", "Definition", "Eligible outputs", "Mean regret", "Max regret", "Lowest-cost", "Headroom"]]
    defs = {"R0": "Best fixed policy on training contexts (DTT)", "R1": "One demand split shared by both plans",
            "R2": "One fitted demand split per plan", "R3": "Multi-output regression tree, depth 1",
            "R4": "Regression tree, depth 3, min. leaf 2", "R5": "Best observed policy in hindsight"}
    chs = {"R0": "one fixed policy", "R1": "SP or DTT", "R2": "SP or DTT", "R3": "SP, DTT or TECO10",
           "R4": "SP, DTT or TECO10", "R5": "SP, DTT or TECO10"}
    for k in ("R0", "R1", "R2", "R3", "R4", "R5"):
        v = L[k]
        rows.append([k, defs[k], chs[k], f5(v["mean"]) if v["mean"] else "0", f5(v["max"]) if v["max"] else "0",
                     f"{v['lowest']} / 24", "—" if k == "R0" else f"{v['captured']:.1f}%"])
    tb = D.s.shapes.add_table(len(rows), 7, 548640, int(1.95 * 914400), int(12.13 * 914400), int(3.3 * 914400)).table
    for j, wv in enumerate((0.95, 4.25, 2.0, 1.25, 1.2, 1.3, 1.18)):
        tb.columns[j].width = int(wv * 914400)
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            cl = tb.cell(i, j)
            cl.text = val
            run = cl.text_frame.paragraphs[0].runs[0]
            run.font.size = Pt(16 if i else 15)
            run.font.bold = (i == 0) or (r[0] in ("R2", "R4") and j in (0, 3))
            run.font.name = BODY
            run.font.color.rgb = rgb(C["white"] if i == 0 else INK)
            cl.fill.solid()
            cl.fill.fore_color.rgb = rgb(NAVY if i == 0 else (C["teal_l"] if r[0] in ("R2", "R4") else
                                                              (C["white"] if i % 2 else C["tile"])))
            cl.margin_left = cl.margin_right = 91440
    tiles(D, [("Capacity adds nothing", "Beyond one split per plan, extra depth changes no decision cost here."),
              ("Prediction vs decision", f"Held-out error {N['mae_time']:.1f} s and {N['mae_co2']:.1f} g, yet "
               f"{L['R4']['lowest']} of 24 lowest-cost choices."),
              ("Misses and names", "Both miss D009, D011, D014; names differ in the ties D010, D012, D016.")],
          y0=5.5, h=1.38, size=15)


def a4(D):
    D.slide("A4", hidden=True)
    aheader(D, "A4", "What exactly goes wrong when a demand level is missing?")
    from pptx.util import Pt
    from pptlib import rgb
    rows = [["Held-out level", "Named fixed DTT", "Tree selector R4", "Fold-fitted fixed policy"]]
    for q in ("720", "1200", "1680"):
        f = LODO[q]
        rows.append([f"{int(q):,} veh/h", f5(f["dtt"]) if f["dtt"] else "0", f5(f["tree"]),
                     f"{f5(f['fold_sbs_regret'])} ({f['fold_sbs']})"])
    rows.append(["Pooled", f5(LODOP["dtt"]), f5(LODOP["tree"]), f5(LODOP["fold_sbs"])])
    tb = D.s.shapes.add_table(len(rows), 4, 548640, int(2.0 * 914400), int(7.3 * 914400), int(2.55 * 914400)).table
    for j, wv in enumerate((1.75, 1.65, 1.75, 2.15)):
        tb.columns[j].width = int(wv * 914400)
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            cl = tb.cell(i, j)
            cl.text = val
            run = cl.text_frame.paragraphs[0].runs[0]
            run.font.size = Pt(16); run.font.name = BODY; run.font.bold = (i == 0 or i == len(rows) - 1)
            run.font.color.rgb = rgb(C["white"] if i == 0 else INK)
            cl.fill.solid(); cl.fill.fore_color.rgb = rgb(NAVY if i == 0 else (C["tile"] if i % 2 == 0 else C["white"]))
    text(D, 8.15, 2.0, 4.58, 2.6, [[("Two fixed baselines", {"bold": True, "color": C["teal_d"], "size": 19})],
                                   "Named DTT: best fixed policy on the full benchmark, a retrospective choice.",
                                   "Fold-fitted: chosen from the training levels only (DTT, DTT, TECO10)."],
         size=16, color=INK, after=6, name="baselines")
    raw = U["raw veh/h"]
    text(D, 0.6, 4.78, 12.13, 2.1, [[("Scaling. ", {"bold": True, "color": C["coral"]}),
                                     (f"Demand in veh/s or in thousands of veh/h reproduces the pooled {f5(LODOP['tree'])}. Raw "
                                      f"veh/h gives {f5(raw['folds']['1200']['tree'])} in the 1,200 fold and "
                                      f"{f5(raw['pooled'])} pooled: with 720 and 1,680 in training the split sits at 1,200, "
                                      "exactly on the held-out level.", {})],
                                    [("Provenance. ", {"bold": True, "color": C["coral"]}),
                                     ("Recomputed from the archived run table with the archived analysis script. Its results "
                                      "file keeps the fold choices but not the predicted costs; an earlier archive lists the "
                                      "original cross-validation code and forecasts as unavailable. Records do not establish "
                                      "when the input unit was chosen.", {})]],
         size=16, color=INK, after=6, name="sensitivity")


def a5(D):
    D.slide("A5", hidden=True)
    aheader(D, "A5", "Do journey time and CO₂ really pull in different directions here?")
    tiles(D, [("Weight sensitivity", "Time weight from 0 to 1: 78.1% to 81.7% of headroom recovered; no selector decision "
               "changes; the hindsight winner changes in one context (D011)."),
              ("Criteria nearly collinear", "Within a context, journey time and CO₂ correlate at 0.96 across the three "
               "policies. Stopped time as a third criterion changes 2 of 24 preferred policies."),
              ("Emission estimator", "Average error acceptable (WAPE 14.71%, bias −0.32%), but in a separate 232-run route "
               "probe the lowest-estimated route was best in only 3 of 8 panels.")], y0=2.0, h=2.75, size=17)
    text(D, 0.6, 4.95, 12.13, 1.9, ["Pure eco-routing (ECO) matched SP in 21 of 24 contexts and failed the route-ordering "
                                    "screen (mean selection loss 21.62% against a 10% criterion): a diagnostic, outside the "
                                    "portfolio.", "The 95th-percentile journey time changes 2 of 24 preferred policies; route "
                                    "distance changes none."], size=17, color=INK, after=6, name="eco")


def a6(D):
    D.slide("A6", hidden=True)
    aheader(D, "A6", "Does the selector hold between the tested demand levels?")
    # left: paired SP - TECO10 gap under arterial priority
    card(D, 0.6, 2.0, 6.55, 4.85, name="lc")
    text(D, 0.85, 2.08, 6.1, 0.42, [[("J(SP) − J(TECO10)", {"bold": True}), (", arterial priority (> 0 favours TECO10)", {"size": 14, "color": C["grey"]})]],
         size=18, color=NAVY, name="lt")
    y0, y1, vmin, vmax = 2.85, 5.85, -0.10, 0.15
    Y = lambda v: y1 - (v - vmin) / (vmax - vmin) * (y1 - y0)
    for k, q in enumerate((1080, 1320)):
        x0 = 1.55 + k * 2.85
        text(D, x0, 2.5, 2.6, 0.3, f"{q:,} veh/h", size=15, bold=True, color=NAVY, align="c", name=f"pq{q}")
        line(D, x0, Y(0), x0 + 2.6, Y(0), C["grey2"], 1.0, dash=MSO_LINE.DASH, name=f"zero{q}")
        for i, r in enumerate(("None", "U", "C", "L")):
            x = x0 + 0.33 + i * 0.65
            v = [float(e["dJ_SP_minus_TECO10"]) for e in EXT_PAIRED if int(e["demand"]) == q and e["restr"] == r]
            for jx, vv in enumerate(v):
                box(D, x - 0.07 + (jx - 1) * 0.08, Y(vv) - 0.07, 0.14, 0.14, fill=C["teco"], shape=MSO_SHAPE.OVAL,
                    name=f"pd{q}{r}{jx}")
            m = sum(v) / len(v)
            line(D, x - 0.2, Y(m), x + 0.2, Y(m), NAVY, 2.5, name=f"pm{q}{r}")
            text(D, x - 0.32, 5.92, 0.64, 0.3, {"None": "none", "U": "upper", "C": "central", "L": "lower"}[r], size=12,
                 color=C["grey"], align="c", name=f"pr{q}{r}")
    for v in (-0.1, 0, 0.1):
        text(D, 0.68, Y(v) - 0.14, 0.8, 0.28, f"{v:+.1f}" if v else "0", size=12, color=C["grey"], align="r", name=f"py{v}")
    text(D, 0.85, 6.25, 6.1, 0.55, "Dots: 3 paired seeds; bar: context mean. SP and TECO10 tie exactly in 6 of 8 contexts.",
         size=14, color=INK, name="lnote")
    # right: frozen selectors on the 16 new contexts
    text(D, 7.4, 2.0, 5.3, 0.42, "Frozen selectors, 16 new contexts", size=19, bold=True, color=C["teal_d"], name="rt")
    from pptx.util import Pt
    from pptlib import rgb
    A = EXT["all_16"]
    rows = [["Selector", "Mean regret", "Lowest-cost"]] + [[lab, f5(A[k]["mean_regret"]), f"{A[k]['lowest_cost']} / 16"]
            for lab, k in (("Fixed DTT", "fixed"), ("R2 (SP or DTT)", "R2"), ("R4 restricted to SP, DTT", "R4_SP_DTT"),
                           ("R4 (SP, DTT, TECO10)", "R4_full"), ("Lookup rule, 3 policies", "simple_rule3"))]
    tb = D.s.shapes.add_table(len(rows), 3, int(7.4 * 914400), int(2.5 * 914400), int(5.33 * 914400), int(2.6 * 914400)).table
    for j, wv in enumerate((2.6, 1.3, 1.43)):
        tb.columns[j].width = int(wv * 914400)
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            cl = tb.cell(i, j); cl.text = val
            run = cl.text_frame.paragraphs[0].runs[0]
            run.font.size = Pt(15); run.font.name = BODY; run.font.bold = (i == 0)
            run.font.color.rgb = rgb(C["white"] if i == 0 else INK)
            cl.fill.solid(); cl.fill.fore_color.rgb = rgb(NAVY if i == 0 else (C["tile"] if i % 2 == 0 else C["white"]))
    text(D, 7.4, 5.25, 5.33, 1.6, ["1,080 and 1,320 veh/h, 4 restrictions × 2 plans, seeds 8201–8203: 144 runs, all valid.",
                                   "Access to TECO10 changes 8 decisions but 2 outcomes: worse at 1,080 (central), better "
                                   "at 1,320 (central), where DTT is still best."], size=14, color=INK, after=4, name="rnote")


TALK = [f"s{i:02d}" for i in range(1, 25)]
ANNEX = [f"A{i}" for i in range(1, 7)]
PHYS = TALK[:23] + ANNEX + ["s24"]          # physical slide order
FUNCS = {**{f"s{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 25)}, **{a: globals()[a.lower()] for a in ANNEX}}
ORDER = [FUNCS[lb] for lb in PHYS]
SECTION_LIST = [("Opening", ["s01", "s02"]), ("1 Problem", ["s03", "s04"]),
                ("2 Experimental design", ["s05", "s06", "s07", "s08", "s09", "s10"]),
                ("3 Policy regimes", ["s11", "s12", "s13"]), ("4 Decision value", ["s14", "s15", "s16", "s17", "s18"]),
                ("5 Generalisation", ["s19", "s20", "s21", "s22"]), ("6 Conclusion", ["s23"]),
                ("Annex A1–A6 (hidden)", ANNEX), ("Closing", ["s24"])]
SHORT = ["s01", "s02", "s03", "s04", "s06", "s07", "s09", "s11", "s12", "s14", "s15", "s16", "s18", "s20", "s23", "s24"]
