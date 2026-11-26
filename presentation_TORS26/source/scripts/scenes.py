"""Scene description for the 30-slide TORS'26 deck (24 talk slides + A1-A6).
Every number is read from data/numbers.json (recomputed from the archived run table)."""
import json, os
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE
from pptlib import (Deck, C, POLCOL, POLCOL_L, POLCOL_D, HEAD, BODY, W, H, box, text, line, sym, picture)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = json.load(open(os.path.join(ROOT, "data", "numbers.json")))
LOGO = os.path.join(ROOT, "assets")
L = N["ladder"]
WIN = N["winners"]; TIES = N["ties"]; MARG = N["margins"]
CTX = N["context_table"]
PH = N["physical"]
LODO = N["lodo"]; LODOP = N["lodo_pooled"]


def f5(x):
    return f"{x:.5f}"


RR = 0.13   # rounded-corner adjustment

# ------------------------------------------------------------------ sections
SECTIONS = ["Question", "Benchmark", "Regimes", "Decision value", "Transfer", "Conclusion"]
SEC_OF = {}
for i, rng in enumerate([(1, 4), (5, 9), (10, 12), (13, 18), (19, 21), (22, 24)]):
    for n in range(rng[0], rng[1] + 1):
        SEC_OF[n] = i


def header(D, n, title, src=None, backup_link=None):
    """Active section label, six-dot progress, slide counter, title, source footer."""
    si = SEC_OF[n]
    dark = D.dark
    muted = C["d_muted"] if dark else C["grey"]
    acc = C["d_teal"] if dark else C["teal"]
    text(D, 0.6, 0.3, 6.0, 0.3, [[(f"{si+1:02d}   ", {"bold": True, "color": acc}),
                                  (SECTIONS[si].upper(), {"bold": True, "color": muted})]],
         size=13, name="hdr_section")
    for j in range(6):
        cx = 10.62 + j * 0.24
        box(D, cx, 0.39, 0.12, 0.12, fill=(acc if j == si else None),
            line=(acc if j == si else (C["d_line"] if dark else C["rule"])), lw=1.0,
            shape=MSO_SHAPE.OVAL, name=f"hdr_dot{j+1}")
    text(D, 12.05, 0.3, 0.68, 0.3, f"{n:02d} / 24", size=14, color=muted, align="r", name="hdr_counter")
    if title:
        text(D, 0.6, 0.64, 12.1, 0.75, title, size=34, bold=True, font=HEAD,
             color=(C["d_text"] if dark else C["navy"]), name="title")
    if src:
        text(D, 0.6, 7.03, 10.4, 0.3, src, size=11, color=(C["d_muted"] if dark else C["grey2"]), name="footer_source")
    if backup_link:
        b = text(D, 11.55, 6.97, 1.18, 0.36, f"{backup_link}  ›", size=13, bold=True, color=C["teal"],
                 fill=C["teal_l"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, align="c", anchor="m",
                 name=f"link_{backup_link}")
        D.link(b, backup_link)


def bheader(D, code, title, question, ret):
    text(D, 0.6, 0.3, 6.0, 0.3, [[("QUESTIONS   ", {"bold": True, "color": C["teal"]}),
                                  ("BACKUP", {"bold": True, "color": C["grey"]})]], size=13, name="hdr_section")
    # backup navigator A1..A6
    for j in range(6):
        c = f"A{j+1}"
        t = text(D, 9.18 + j * 0.6, 0.27, 0.52, 0.34, c, size=13, bold=True,
                 color=(C["white"] if c == code else C["teal"]),
                 fill=(C["teal"] if c == code else C["teal_l"]), shape=MSO_SHAPE.ROUNDED_RECTANGLE,
                 radius=0.4, align="c", anchor="m", name=f"nav_{c}")
        if c != code:
            D.link(t, c)
    text(D, 0.6, 0.64, 12.1, 0.75, f"{code}  ·  {title}", size=32, bold=True, font=HEAD, color=C["navy"], name="title")
    text(D, 0.6, 1.34, 12.1, 0.42, f"“{question}”", size=20, italic=True, color=C["teal_d"], name="question")
    b = text(D, 0.6, 6.97, 2.6, 0.36, f"‹  back to slide {ret}", size=13, bold=True, color=C["teal"],
             fill=C["teal_l"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, align="c", anchor="m",
             name="link_back")
    D.link(b, f"s{ret:02d}")


# ------------------------------------------------------------------ network
def network(D, cols, rows, ox, dx_, jsz=0.2, dark=True, lw=2.0, labels=False, prefix="!!net_", restr=False,
            bgflow=False, at_restr=None):
    """3 x 4 mesh. cols: 4 x positions, rows: (upper, central, lower) y positions; ox/dx_: O and D x."""
    lc = C["d_line"] if dark else "8FA3AF"
    jc = C["d_text"] if dark else C["navy"]
    yc = rows[1]
    lanes = {0: lw, 1: lw, 2: lw * 2.1}   # upper 1 lane, central 1 lane, lower 2 lanes
    for r, y in enumerate(rows):
        for c in range(3):
            line(D, cols[c], y, cols[c + 1], y, lc, lanes[r], name=f"{prefix}h{r}{c}")
    for c, x in enumerate(cols):
        line(D, x, rows[0], x, rows[1], lc, lw, name=f"{prefix}vu{c}")
        line(D, x, rows[1], x, rows[2], lc, lw, name=f"{prefix}vl{c}")
    line(D, ox, yc, cols[0], yc, lc, lw * 1.6, name=f"{prefix}src")
    line(D, cols[3], yc, dx_, yc, lc, lw * 1.6, name=f"{prefix}snk")
    if bgflow:
        for c in (1, 2):
            x = cols[c]
            line(D, x, rows[0] - 0.55, x, rows[0], lc, lw, dash=MSO_LINE.DASH, name=f"{prefix}bgN{c}")
            line(D, x, rows[2], x, rows[2] + 0.55, lc, lw, dash=MSO_LINE.DASH, name=f"{prefix}bgS{c}")
    if restr:
        for r, y in enumerate(rows):
            mx = (cols[1] + cols[2]) / 2
            box(D, mx - 0.2, y - 0.07, 0.4, 0.14, fill=C["coral"], name=f"{prefix}restr{r}", at=at_restr)
    for r, y in enumerate(rows):
        for c, x in enumerate(cols):
            box(D, x - jsz / 2, y - jsz / 2, jsz, jsz, fill=(C["navy"] if dark else C["white"]), line=jc, lw=1.5,
                name=f"{prefix}j{r}{c}")
    nsz = jsz * 2.3
    for lab, x in (("O", ox), ("D", dx_)):
        text(D, x - nsz / 2, yc - nsz / 2, nsz, nsz, lab, size=18 if nsz > 0.45 else 15, bold=True,
             color=C["white"], fill=(C["teal"] if not dark else "1E8C85"), shape=MSO_SHAPE.OVAL,
             align="c", anchor="m", name=f"{prefix}node{lab}")


NET_DARK = dict(cols=[7.45, 8.75, 10.05, 11.35], rows=[2.35, 3.75, 5.15], ox=6.5, dx_=12.3)


# ------------------------------------------------------------------ context grid
GX0, CW, CG = 2.45, 1.16, 0.07
GY0, RH, RG = 2.42, 1.0, 0.1
DEM = [720, 1200, 1680]
RES = ["None", "U", "C", "L"]
RES_LAB = {"None": "No restriction", "U": "Upper", "C": "Central", "L": "Lower"}
SIG = ["Balanced", "Arterial"]


def ctx_id(q, r, s):
    i = DEM.index(q) * 8 + RES.index(r) * 2 + SIG.index(s) + 1
    return f"D{i:03d}"


def cell_xy(cid):
    i = int(cid[1:]) - 1
    return GX0 + (i % 8) * (CW + CG), GY0 + (i // 8) * (RH + RG)


def grid_frame(D, at_res=None, at_sig=None, at_rows=None, skip_rows=()):
    for k, q in enumerate(DEM):
        if q in skip_rows:
            continue
        y = GY0 + k * (RH + RG)
        text(D, 0.6, y + 0.22, 1.75, 0.6, [[(f"{q:,}", {"bold": True, "size": 24}), ("  veh/h", {"size": 16, "color": C["grey"]})]],
             size=22, color=C["navy"], name=f"rowlab{q}", at=at_rows)
    for k, r in enumerate(RES):
        x = GX0 + 2 * k * (CW + CG)
        text(D, x, 1.6, 2 * CW + CG, 0.38, RES_LAB[r], size=20, bold=True, color=C["navy"], align="c", name=f"reslab{r}",
             at=at_res)
        for j, s in enumerate(SIG):
            text(D, x + j * (CW + CG), 1.98, CW, 0.32, s, size=17, color=C["grey"], align="c", name=f"siglab{r}{s}",
                 at=at_sig)


def cell(D, cid, x=None, y=None, state="neutral", prefix="!!", at=None, delay=0, move=None, dots=False,
         show_unc=True):
    if x is None:
        x, y = cell_xy(cid)
    win = WIN[cid]
    pol = win[0]
    if state == "neutral":
        box(D, x, y, CW, RH, fill=C["tile"], line=C["rule"], lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR,
            name=f"{prefix}cell_{cid}", at=at, delay=delay, move=move)
        text(D, x + 0.07, y + 0.05, 0.6, 0.25, cid, size=11, color=C["grey2"], name=f"{prefix}id_{cid}", at=at,
             delay=delay, move=move)
        if dots:
            for k in range(3):
                box(D, x + 0.34 + k * 0.2, y + RH - 0.3, 0.13, 0.13, fill=C["grey2"], shape=MSO_SHAPE.OVAL,
                    name=f"{prefix}rep{k+1}_{cid}", at=at, delay=delay, move=move)
        return
    box(D, x, y, CW, RH, fill=POLCOL_L[pol], line=POLCOL[pol], lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR,
        name=f"{prefix}cell_{cid}", at=at, delay=delay, move=move)
    text(D, x + 0.07, y + 0.05, 0.6, 0.25, cid, size=11, color=C["grey"], name=f"{prefix}id_{cid}", at=at, delay=delay,
         move=move)
    sym(D, pol, x + CW / 2, y + 0.38, 0.32, name=f"{prefix}sym_{cid}", at=at, delay=delay, move=move)
    text(D, x, y + 0.6, CW, 0.32, pol, size=17, bold=True, color=POLCOL_D[pol], align="c", name=f"{prefix}lab_{cid}",
         at=at, delay=delay, move=move)
    if cid in TIES:
        sym(D, "TECO10", x + CW - 0.2, y + 0.2, 0.22, name=f"{prefix}tie_{cid}", at=at, delay=delay, move=move,
            outline=C["white"])
    if show_unc and not MARG[cid]["resolved"]:
        box(D, x - 0.04, y - 0.04, CW + 0.08, RH + 0.08, line=C["coral"], lw=2.0, dash=MSO_LINE.DASH,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR, name=f"{prefix}unc_{cid}", at=at, delay=delay, move=move)


def map_legend(D, y=5.9, at=None, ties=True, unc=True):
    for pol, x, w in (("SP", 2.45, 0.8), ("DTT", 3.55, 0.9), ("TECO10", 4.75, 1.3)):
        sym(D, pol, x + 0.15, y + 0.2, 0.26, at=at, name=f"leg_{pol}")
        text(D, x + 0.38, y + 0.03, w, 0.34, pol, size=17, color=C["ink"], at=at, name=f"leglab_{pol}")
    if ties:
        sym(D, "TECO10", 6.6, y + 0.2, 0.2, at=at, name="leg_tie")
        text(D, 6.8, y + 0.05, 2.7, 0.34, "corner diamond: SP = TECO10 tie", size=14, color=C["grey"], at=at,
             name="leglab_tie")
    if unc:
        box(D, 9.55, y + 0.06, 0.34, 0.28, line=C["coral"], lw=2, dash=MSO_LINE.DASH, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
            radius=0.2, at=at, name="leg_unc")
        text(D, 10.0, y + 0.04, 2.75, 0.34, "dashed: SP–DTT margin ≤ 2 SE", size=15, color=C["grey"], at=at,
             name="leglab_unc")


# ------------------------------------------------------------------ small shared pieces
def card(D, x, y, w, h, fill=C["white"], line_=C["rule"], name=None, at=None, dark=False):
    return box(D, x, y, w, h, fill=fill, line=line_, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06,
               name=name, at=at)


def bracket_v(D, x, y1, y2, color, name, at=None, w=0.16, right=True, lw=2.25, delay=0):
    return box(D, x, y1, w, y2 - y1, line=color, lw=lw,
               shape=(MSO_SHAPE.RIGHT_BRACKET if right else MSO_SHAPE.LEFT_BRACKET), name=name, at=at, delay=delay)


def chip(D, x, y, pol, label=None, at=None, name=None, w=None, h=0.5, size=18, faded=False):
    w = w or (1.35 if pol != "TECO10" else 1.75)
    col = POLCOL.get(pol, C["grey"])
    box(D, x, y, w, h, fill=(C["white"] if faded else POLCOL_L.get(pol, C["tile"])), line=col, lw=1.25,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, name=(name or f"chip_{pol}") + "_bg", at=at)
    if pol in POLCOL:
        sym(D, pol, x + 0.3, y + h / 2, 0.26, name=(name or f"chip_{pol}") + "_sym", at=at)
        text(D, x + 0.52, y, w - 0.55, h, label or pol, size=size, bold=True, color=POLCOL_D[pol], anchor="m",
             name=(name or f"chip_{pol}") + "_lab", at=at)
    else:
        text(D, x, y, w, h, label, size=size, bold=True, color=C["grey"], anchor="m", align="c",
             name=(name or "chip") + "_lab", at=at)


# ======================================================================= SLIDES
def s01(D):
    D.slide("s01", dark=True, transition=("fade", 400))
    network(D, **NET_DARK)
    text(D, 0.6, 0.55, 6.0, 0.35, "IC_TORS’26   ·   SUBMISSION 769337", size=14, bold=True, color=C["d_teal"],
         name="kicker")
    text(D, 0.6, 1.2, 5.7, 1.8, "When should an urban network switch routing policies?", size=38, bold=True,
         font=HEAD, color=C["d_text"], spacing=0.95, name="!!question")
    text(D, 0.6, 3.15, 5.6, 1.2, "Regime-Dependent Selection of Urban Routing Policies: Decision Value and "
         "Generalisation Limits in a Signalised Network", size=18, color=C["d_muted"], name="paper_title", spacing=1.0)
    text(D, 0.6, 4.45, 5.8, 0.4, [[("Mohamed Yessine Naifar", {"bold": True}), (" ¹ ²   ·   Ahmed Frikha ¹   ·   Nadir Farhi ²", {})]],
         size=16, color=C["d_text"], name="authors")
    text(D, 0.6, 4.88, 6.2, 0.62, ["¹ OLID Laboratory, ISGIS, University of Sfax, Tunisia",
                                   "² COSYS-GRETTIA, Université Gustave Eiffel, France"], size=14, color=C["d_muted"],
         name="affiliations")
    box(D, 0.6, 5.85, 6.3, 0.95, fill=C["white"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12, name="logo_card")
    x = 0.78
    for f, w_, d in (("logo_olid.png", 0.98, "OLID Laboratory logo"), ("logo_isgi.png", 1.0, "ISGI Sfax logo"),
                     ("logo_sfax.png", 0.56, "University of Sfax logo"),
                     ("logo_eiffel.png", 2.2, "Université Gustave Eiffel, COSYS department logo")):
        picture(D, os.path.join(LOGO, f), x, 5.97 if f != "logo_sfax.png" else 5.95, w=w_, name=f"logo_{f[5:-4]}", descr=d)
        x += w_ + 0.36
    text(D, 6.5, 6.25, 6.0, 0.3, "Synthetic signalised mesh  ·  primary flow from O to D  ·  schematic",
         size=12, color=C["d_muted"], align="r", name="net_caption")


def s02(D):
    D.slide("s02", dark=True, transition=("morph", 900))
    header(D, 2, None, src="Simulated means over the 8 contexts of each demand level × 3 paired seeds (primary flow). "
           "Entry delay = waiting time before a vehicle can enter the network.")
    network(D, **NET_DARK)
    nd = NET_DARK
    yc = nd["rows"][1]
    text(D, 0.6, 0.64, 6.0, 0.6, "Same roads, same signals, two demand levels", size=26, bold=True, font=HEAD,
         color=C["d_text"], name="title")
    # 720 readout (initial)
    text(D, 0.6, 1.55, 5.6, 0.95, [[("720", {"bold": True, "size": 60}), ("  veh/h", {"size": 24, "color": C["d_muted"]})]],
         color=C["d_text"], name="read720")
    text(D, 0.6, 2.55, 5.6, 0.45, [[("SP", {"bold": True, "color": C["d_sp"]}), (" journeys are 17.9 s shorter than with ", {}),
                                    ("DTT", {"bold": True, "color": C["d_dtt"]})]], size=20, color=C["d_text"], name="cap720")
    line(D, nd["ox"] + 0.25, yc - 0.32, nd["dx_"] - 0.25, yc - 0.32, C["d_teal"], 1.5, arrow=True, name="flow720")
    # click 1: 1,680
    text(D, 0.6, 1.55, 5.6, 0.95, [[("1,680", {"bold": True, "size": 60}), ("  veh/h", {"size": 24, "color": C["d_muted"]})]],
         color=C["d_text"], fill=C["navy"], name="read1680", at=1)
    text(D, 0.6, 2.55, 5.6, 0.45, "vehicles queue before they can enter", size=20, color=C["d_text"],
         fill=C["navy"], name="cap1680", at=1)
    line(D, nd["ox"] + 0.25, yc - 0.32, nd["dx_"] - 0.25, yc - 0.32, C["d_teal"], 6.0, arrow=True, name="flow1680", at=1)
    for k in range(7):
        box(D, nd["ox"] - 0.065, yc - 0.5 - k * 0.19, 0.13, 0.13, fill=C["d_muted"], shape=MSO_SHAPE.OVAL,
            name=f"queue{k+1}", at=1, delay=k * 60)
    text(D, 4.45, yc - 1.82, 1.9, 0.3, "queue at entry (schematic)", size=12, color=C["d_muted"], align="r",
         name="queue_lab", at=1)
    # click 2: SP vs DTT entry delay
    line(D, nd["ox"] + 0.25, yc, nd["dx_"] - 0.25, yc, C["d_sp"], 5.0, name="sp_route", at=2, eff="wipe_left", dur=700)
    for k, (pol, val, desc, col) in enumerate((("SP", "447.5 s", "shortest path, central corridor", C["d_sp"]),
                                               ("DTT", "6.3 s", "lowest estimated travel time", C["d_dtt"]))):
        x = 0.6 + k * 2.9
        box(D, x, 3.35, 2.65, 2.15, fill=C["navy2"], line=col, lw=1.75, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08,
            name=f"card_{pol}", at=2, delay=k * 150)
        sym(D, pol, x + 0.38, 3.78, 0.36, dark=True, name=f"cardsym_{pol}", at=2, delay=k * 150)
        text(D, x + 0.7, 3.55, 1.9, 0.45, pol, size=22, bold=True, color=col, name=f"cardpol_{pol}", at=2, delay=k * 150)
        text(D, x + 0.25, 4.15, 2.3, 0.75, val, size=40, bold=True, color=C["d_text"], name=f"cardval_{pol}", at=2,
             delay=k * 150)
        text(D, x + 0.25, 4.88, 2.3, 0.55, ["mean entry delay", desc], size=13, color=C["d_muted"],
             name=f"carddesc_{pol}", at=2, delay=k * 150)
    # click 3: the question
    text(D, 0.6, 5.75, 6.0, 0.95, "When should the operator switch policies, and what is switching worth?", size=24,
         italic=True, bold=True, font=HEAD, color=C["d_teal"], name="question_s02", at=3)


def s03(D):
    D.slide("s03")
    header(D, 3, "The policy is chosen before the trips begin", src="Problem statement: two-level decision. "
           "This study evaluates level 1; the routing policies are used unchanged.")
    # stage 1
    card(D, 0.6, 1.6, 12.13, 2.45, name="stage1_bg")
    text(D, 0.85, 1.72, 11.5, 0.45, [[("1   ", {"bold": True, "color": C["teal"]}), ("Before the episode: the operator activates one policy", {"bold": True})]],
         size=22, color=C["navy"], name="stage1_title")
    for k, lab in enumerate(("scheduled demand", "announced restriction", "signal plan")):
        text(D, 0.95, 2.35 + k * 0.53, 2.75, 0.44, lab, size=18, color=C["ink"], fill=C["tile"], line=C["rule"],
             shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align="c", anchor="m", name=f"input{k}")
        line(D, 3.72, 2.57 + k * 0.53, 4.55, 2.9, C["grey2"], 1.25, name=f"in_arrow{k}")
    text(D, 4.6, 2.5, 2.4, 0.8, ["selector", ""], size=22, bold=True, color=C["white"], fill=C["teal"],
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, align="c", anchor="m", name="selector")
    text(D, 4.6, 2.98, 2.4, 0.3, "R0–R5, see slide 9", size=13, color=C["teal_l"], align="c", name="selector_sub")
    line(D, 7.05, 2.9, 7.85, 2.9, C["teal"], 2.0, arrow=True, name="sel_arrow")
    for k, pol in enumerate(("SP", "DTT", "TECO10")):
        x = 8.15 + k * 1.45
        sym(D, pol, x + 0.4, 2.75, 0.5, name=f"opt_{pol}")
        text(D, x - 0.1, 3.08, 1.0, 0.35, pol, size=17, bold=True, color=POLCOL_D[pol], align="c", name=f"optlab_{pol}")
    box(D, 9.48, 2.33, 0.95, 1.18, line=C["teal"], lw=2.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, name="active_ring")
    text(D, 8.0, 3.55, 4.6, 0.35, "one policy for the whole episode (example: DTT)", size=15, color=C["grey"],
         align="c", name="active_note")
    # stage 2 (click 1)
    card(D, 0.6, 4.25, 12.13, 2.0, name="stage2_bg", at=1)
    text(D, 0.85, 4.37, 11.5, 0.45, [[("2   ", {"bold": True, "color": C["teal"]}), ("At each departure: the active policy assigns the route", {"bold": True})]],
         size=22, color=C["navy"], name="stage2_title", at=1)
    text(D, 0.95, 5.1, 2.75, 0.5, "a vehicle departs", size=18, color=C["ink"], fill=C["tile"], line=C["rule"],
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align="c", anchor="m", name="veh", at=1)
    line(D, 3.75, 5.35, 4.55, 5.35, C["grey2"], 1.5, arrow=True, name="veh_arrow", at=1)
    sym(D, "DTT", 5.05, 5.35, 0.5, name="assign_sym", at=1)
    text(D, 5.45, 5.13, 2.3, 0.45, "one route, assigned once", size=17, color=C["ink"], name="assign_lab", at=1)
    # schematic route O -> D
    xs = [8.2, 9.1, 10.0, 10.9, 11.8]
    for k in range(4):
        line(D, xs[k], 5.35, xs[k + 1], 5.35, "B9C6CE", 1.5, name=f"r2_h{k}", at=1)
    line(D, xs[0], 5.35, xs[1], 4.95, C["dtt"], 3.0, name="r2_a", at=1, eff="wipe_left")
    line(D, xs[1], 4.95, xs[3], 4.95, C["dtt"], 3.0, name="r2_b", at=1, eff="wipe_left", delay=200)
    line(D, xs[3], 4.95, xs[4], 5.35, C["dtt"], 3.0, name="r2_c", at=1, eff="wipe_left", delay=400)
    for lab, x in (("O", xs[0]), ("D", xs[4])):
        text(D, x - 0.2, 5.15, 0.4, 0.4, lab, size=14, bold=True, color=C["white"], fill=C["teal"], shape=MSO_SHAPE.OVAL,
             align="c", anchor="m", name=f"r2_{lab}", at=1)
    text(D, 8.0, 5.7, 4.6, 0.35, "route assignment (schematic)", size=13, color=C["grey2"], align="c", name="r2_note", at=1)
    text(D, 0.6, 6.42, 12.1, 0.45, [[("This study evaluates decision 1. ", {"bold": True, "color": C["teal_d"]}),
                                     ("The three routing policies themselves are not modified.", {})]], size=20,
         color=C["ink"], name="scope_line")


def s04(D):
    D.slide("s04")
    header(D, 4, "Three established routing policies", src="Routing policies and settings: estimates use completed "
           "60-s observation intervals; one route per vehicle, assigned at departure.")
    cols = [("SP", "Shortest path", "Minimises route length", "Uses: static route lengths", None),
            ("DTT", "Dynamic travel time", "Minimises estimated travel time", "Uses: travel times of the last complete 60-s interval", 1),
            ("TECO10", "Time-constrained eco-routing", "Minimises estimated CO₂ within 10% of the fastest estimated time",
             "Uses: estimated CO₂ and estimated travel time", 2)]
    for k, (pol, full, obj, info, at) in enumerate(cols):
        x = 0.6 + k * 4.13
        card(D, x, 1.6, 3.87, 3.35, name=f"pcard_{pol}", at=at)
        sym(D, pol, x + 0.6, 2.2, 0.66, name=f"psym_{pol}", at=at)
        text(D, x + 1.12, 1.78, 2.7, 0.5, pol, size=30, bold=True, color=POLCOL_D[pol], name=f"pname_{pol}", at=at)
        text(D, x + 1.12, 2.28, 2.7, 0.4, full, size=15, color=C["grey"], name=f"pfull_{pol}", at=at)
        text(D, x + 0.3, 2.9, 3.35, 1.2, obj, size=22, bold=True, color=C["ink"], name=f"pobj_{pol}", at=at, spacing=0.95)
        text(D, x + 0.3, 4.15, 3.35, 0.7, info, size=16, color=C["grey"], name=f"pinfo_{pol}", at=at)
    # TECO10 allowance schematic (click 2), full width
    card(D, 0.6, 5.13, 12.13, 1.75, fill=C["teco_l"], line_=C["teco"], name="al_card", at=2)
    text(D, 0.9, 5.28, 4.3, 1.5, [[("The 10% allowance", {"bold": True, "size": 20, "color": C["teco_d"]})],
                                  [("candidate routes ranked by estimated travel time; green: lowest estimated CO₂ "
                                    "inside the limit (schematic)", {"size": 15, "color": C["ink"]})]],
         size=18, after=3, name="al_text", at=2)
    bars = [(1.00, False), (1.04, False), (1.07, True), (1.18, False)]   # schematic, not data
    x0, scale = 5.5, 4.9
    for k, (v, chosen) in enumerate(bars):
        y = 5.3 + k * 0.33
        box(D, x0, y, v * scale, 0.22, fill=(C["teco"] if chosen else ("C9D3D9" if v > 1.10 else "9FB0BA")),
            name=f"al_bar{k}", at=2, eff="wipe_left", delay=k * 80)
    bx = x0 + 1.10 * scale
    line(D, bx, 5.22, bx, 6.6, C["teco_d"], 1.75, dash=MSO_LINE.DASH, name="al_limit", at=2)
    text(D, bx + 0.12, 6.45, 2.2, 0.32, "fastest × 1.10", size=15, bold=True, color=C["teco_d"], name="al_limit_lab", at=2)


def s05(D):
    D.slide("s05")
    header(D, 5, "One controlled benchmark network", src="Schematic redrawn from the network definition: 400 m between "
           "columns, 300 m between rows; restriction segment 150 m at speed ratio 0.35.", backup_link="A1")
    cols, rows = [2.3, 4.3, 6.3, 8.3], [2.35, 3.85, 5.35]
    network(D, cols, rows, ox=1.05, dx_=9.55, jsz=0.26, dark=False, lw=2.25, prefix="net5_", restr=True, bgflow=True)
    lab = [("Upper corridor", "40 km/h  ·  1 lane"), ("Central corridor", "50 km/h  ·  1 lane  ·  shortest route"),
           ("Lower corridor", "60 km/h  ·  2 lanes")]
    for k, (a, b) in enumerate(lab):
        text(D, 10.0, rows[k] - 0.36, 2.75, 0.75, [[(a, {"bold": True, "color": C["navy"]})], [(b, {"size": 15, "color": C["grey"]})]],
             size=18, name=f"corr{k}")
    stats = [("12", "signalised junctions"), ("29", "legal routes from O to D"), ("3", "restriction sites, at most one active")]
    for k, (n, t) in enumerate(stats):
        x = 0.6 + k * 4.13
        text(D, x, 6.05, 0.95, 0.7, n, size=40, bold=True, color=C["teal"], font=HEAD, name=f"stat{k}")
        text(D, x + 0.95, 6.18, 3.0, 0.6, t, size=18, color=C["ink"], name=f"statlab{k}")
    box(D, 7.35, 1.6, 0.36, 0.14, fill=C["coral"], name="leg_restr")
    text(D, 7.8, 1.5, 1.9, 0.3, "restriction site", size=14, color=C["grey"], name="leg_restr_lab")
    line(D, 9.85, 1.67, 10.21, 1.67, "8FA3AF", 2.25, dash=MSO_LINE.DASH, name="leg_bg")
    text(D, 10.3, 1.5, 2.45, 0.3, "background flow, 4 streams", size=14, color=C["grey"], name="leg_bg_lab")


def s06(D):
    D.slide("s06")
    header(D, 6, "Twenty-four contexts, all known in advance",
           src="Experimental design. Signal plans share a 60-s cycle: balanced ≈ 26 s / 26 s green, arterial priority ≈ 36 s / 16 s.")
    grid_frame(D, at_res=1, at_sig=2)
    for k, q in enumerate(DEM):
        y = GY0 + k * (RH + RG)
        box(D, GX0, y, 8 * CW + 7 * CG, RH, fill="E4E9EC", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, name=f"band{q}")
        for r in range(4):
            box(D, GX0 + 2 * r * (CW + CG), y, 2 * CW + CG, RH, fill="E9EDF0", line=C["rule"],
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1, name=f"blk{q}{r}", at=1)
    for q in DEM:
        for r in RES:
            for s in SIG:
                cell(D, ctx_id(q, r, s), state="neutral", prefix="g6_", at=2)
    text(D, 0.6, 5.85, 12.1, 0.5, [[("3", {"bold": True, "color": C["teal"]}), (" demand levels   ×   ", {}),
                                    ("4", {"bold": True, "color": C["teal"]}), (" restriction settings   ×   ", {}),
                                    ("2", {"bold": True, "color": C["teal"]}), (" signal plans   =   ", {}),
                                    ("24 contexts", {"bold": True, "color": C["teal"]})]], size=24, align="c",
         color=C["ink"], name="equation", at=2)


def s07(D):
    D.slide("s07")
    header(D, 7, "Six routing configurations, three paired seeds",
           src="Run inventory: 24 × 6 × 3 = 432 main-campaign runs, all completed. A separate 232-run route-probe "
               "campaign screened the emission estimator (A5).", backup_link="A1")
    parts = [("24", "contexts"), ("×", None), ("6", "routing configurations"), ("×", None), ("3", "paired seeds"),
             ("=", None), ("432", "simulation runs")]
    x = 0.9
    for v, lab in parts:
        w = 0.55 if lab is None else 1.95
        text(D, x, 1.5, w, 0.95, v, size=56 if lab else 40, bold=bool(lab), font=HEAD,
             color=(C["teal"] if v == "432" else (C["navy"] if lab else C["grey2"])), align="c", anchor="m",
             name=f"eq_{v}")
        if lab:
            text(D, x - 0.2, 2.45, w + 0.4, 0.38, lab, size=17, color=C["grey"], align="c", name=f"eqlab_{v}")
        x += w + 0.15
    text(D, 0.6, 3.1, 5.0, 0.4, "Decision portfolio", size=18, bold=True, color=C["navy"], name="g1")
    for k, pol in enumerate(("SP", "DTT", "TECO10")):
        chip(D, 0.6 + k * 1.55, 3.55, pol, w=(1.4 if pol != "TECO10" else 1.75))
    text(D, 6.15, 3.1, 3.2, 0.4, "Allowance sensitivity", size=18, bold=True, color=C["grey"], name="g2")
    for k, lab in enumerate(("TECO05", "TECO15")):
        chip(D, 6.15 + k * 1.55, 3.55, "X", label=lab, w=1.4, faded=True, name=f"chip_{lab}")
    text(D, 9.5, 3.1, 3.2, 0.4, "Diagnostic only", size=18, bold=True, color=C["grey"], name="g3")
    chip(D, 9.5, 3.55, "X", label="ECO", w=1.2, faded=True, name="chip_ECO")
    # seeds
    for k, sd in enumerate(("8101", "8102", "8103")):
        text(D, 0.6 + k * 1.05, 4.55, 0.85, 0.85, sd, size=15, bold=True, color=C["white"], fill=C["navy"],
             shape=MSO_SHAPE.OVAL, align="c", anchor="m", name=f"seed{sd}")
    text(D, 3.85, 4.5, 8.8, 1.0, ["Same context, same seed: the same traffic manifest in every configuration.",
                                  "Routing can still change realised movements, entry delays and network states."],
         size=19, color=C["ink"], name="pairing")
    text(D, 0.6, 5.75, 12.13, 0.8, [[("Seeds are averaged within each context: ", {"bold": True}),
                                     ("432 runs give 24 decision instances. The selector is evaluated on 24 contexts.", {})]],
         size=21, color=C["teal_d"], fill=C["teal_l"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, margin=0.25,
         anchor="m", name="instances", at=1)


def s08(D):
    D.slide("s08")
    header(D, 8, [[("One score per context and policy: time and CO", {}), ("2", {"sub": True})]],
           src="Cost definition. References are benchmark-wide means over 24 contexts × 3 portfolio policies; outcomes are "
               "averaged over the three replications before scoring.", backup_link="A5")
    def term(y, a, ref):
        text(D, 0.6, y, 3.3, 1.0, a, size=21, bold=True, color=C["white"], fill=C["navy"], shape=MSO_SHAPE.ROUNDED_RECTANGLE,
             radius=0.15, align="c", anchor="m", name=f"term_{ref[:3]}")
        text(D, 4.0, y, 0.5, 1.0, "÷", size=36, color=C["grey"], align="c", anchor="m", name=f"div_{ref[:3]}")
        text(D, 4.55, y, 2.4, 1.0, [[(ref, {"bold": True, "size": 26})], [("fixed reference", {"size": 15, "color": C["grey"]})]],
             size=22, color=C["navy"], fill=C["white"], line=C["rule"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15,
             align="c", anchor="m", name=f"ref_{ref[:3]}")
        text(D, 7.05, y, 1.0, 1.0, "× ½", size=28, bold=True, color=C["teal"], align="c", anchor="m", name=f"w_{ref[:3]}")
    term(1.85, "mean journey time", "542.844 s")
    text(D, 3.45, 2.95, 1.6, 0.6, "+", size=36, bold=True, color=C["grey"], align="c", anchor="m", name="plus")
    term(3.55, "mean tailpipe CO₂ per vehicle", "1,263.515 g")
    line(D, 8.15, 2.35, 8.9, 3.2, C["grey2"], 1.5, name="j1")
    line(D, 8.15, 4.05, 8.9, 3.3, C["grey2"], 1.5, name="j2")
    text(D, 9.0, 2.55, 3.73, 1.5, [[("normalised cost", {"bold": True, "size": 26})], [("lower is better", {"size": 17})]],
         size=24, color=C["white"], fill=C["teal"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, align="c",
         anchor="m", name="cost")
    text(D, 0.6, 5.15, 12.1, 1.4, ["Equal weights; measured vehicles of the primary flow.",
                                   "Fixed references put every context and policy on one common, retrospective scale."],
         size=21, color=C["ink"], after=6, name="explain")


def s09(D):
    D.slide("s09")
    header(D, 9, "Six selection methods, one evaluation", src="Rule ladder. R0–R4 are fitted on training contexts only; "
           "R5 uses the observed outcomes and is a reference, not a method.", backup_link="A3")
    rows = [("R0", "Best fixed policy identified from the training contexts", ["DTT"], "one policy, fixed"),
            ("R1", "One fitted demand split, shared by both signal plans", ["SP", "DTT"], None),
            ("R2", "One fitted demand split per signal plan", ["SP", "DTT"], None),
            ("R3", "Multi-output regression tree, depth 1", ["SP", "DTT", "TECO10"], None),
            ("R4", "Multi-output regression tree, depth 3, minimum leaf size 2", ["SP", "DTT", "TECO10"], None),
            ("R5", "Best observed policy in each context, known after the outcomes", ["SP", "DTT", "TECO10"], None)]
    text(D, 9.4, 1.5, 3.3, 0.35, "available choices", size=15, color=C["grey"], name="col_choices")
    for k, (code, d, ch, note) in enumerate(rows):
        y = 1.88 + k * 0.78
        fillc = C["teal"] if code in ("R2", "R4") else (C["grey2"] if code == "R5" else C["navy"])
        text(D, 0.6, y, 0.85, 0.6, code, size=22, bold=True, color=C["white"], fill=fillc,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, align="c", anchor="m", name=f"code_{code}")
        text(D, 1.65, y, 7.6, 0.6, d, size=20, color=(C["grey"] if code == "R5" else C["ink"]), anchor="m",
             name=f"def_{code}")
        for j, pol in enumerate(ch):
            sym(D, pol, 9.65 + j * 0.62, y + 0.3, 0.38, name=f"ch_{code}_{pol}")
        if note:
            text(D, 10.3, y, 2.4, 0.6, note, size=14, color=C["grey"], anchor="m", name=f"note_{code}")
    for code, k, lab in (("R2", 2, "simple comparison"), ("R4", 4, "principal learned selector")):
        y = 1.88 + k * 0.78
        box(D, 0.5, y - 0.07, 12.33, 0.74, line=C["teal"], lw=2.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2,
            name=f"hl_{code}", at=1)
        text(D, 11.45, y, 1.35, 0.6, lab, size=13, bold=True, color=C["teal_d"], anchor="m", name=f"hllab_{code}", at=1)
    text(D, 0.6, 6.55, 12.1, 0.38, "R5 is perfect by construction: it knows the observed outcomes.", size=16,
         italic=True, color=C["grey"], name="r5_note", at=1)


def s10(D):
    D.slide("s10")
    header(D, 10, "SP leads at low demand, DTT at high demand",
           src="Regime map: policy with the lowest observed normalised cost per context (3 paired seeds averaged).")
    grid_frame(D)
    for cid in sorted(WIN):
        q = CTX[cid]["demand"]
        cell(D, cid, state="neutral", prefix="base_")
        if q != 1200:
            cell(D, cid, state="winner", at=(1 if q == 720 else 2), delay=(int(cid[1:]) - 1) % 8 * 60)
    map_legend(D)
    text(D, 0.6, 6.45, 12.1, 0.4, "720 veh/h: SP lowest in 8 of 8 (tied with TECO10 in 3)   ·   1,680 veh/h: DTT lowest in 8 of 8",
         size=17, bold=True, color=C["navy"], name="summary", at=2)


def s11(D):
    D.slide("s11", transition=("morph", 700))
    header(D, 11, "The middle demand level has several winners", src="Regime map: policy with the lowest observed "
           "normalised cost per context (3 paired seeds averaged).", backup_link="A2")
    grid_frame(D)
    for cid in sorted(WIN):
        q = CTX[cid]["demand"]
        if q == 1200:
            cell(D, cid, state="neutral", prefix="base_")
            cell(D, cid, state="winner", at=1, delay=(int(cid[1:]) - 9) * 70)
        else:
            cell(D, cid, state="winner")
    map_legend(D)
    w = N["winners_by_demand"]["1200"]
    text(D, 0.6, 6.45, 12.1, 0.4, f"1,200 veh/h: TECO10 alone lowest in {w['TECO10']}  ·  DTT in {w['DTT']}  ·  "
         f"SP = TECO10 tie in {w['SP+TECO10']}     (all 6 ties: arterial priority)",
         size=17, bold=True, color=C["navy"], name="summary", at=1)


LOWER = [("Balanced", "D007", "D015", "D023"), ("Arterial", "D008", "D016", "D024")]
AXX = {720: 3.3, 1200: 6.9, 1680: 10.5}
AXY = {"Balanced": 2.05, "Arterial": 3.9}


def s12(D):
    D.slide("s12", transition=("morph", 1000))
    header(D, 12, "Signal timing shifts the observed switch interval",
           src="Switching brackets from the regime map. Intervals lie between sampled demand levels: the switch point "
               "itself is not observed.", backup_link="A2")
    text(D, 0.6, 1.5, 6.0, 0.4, "Lower restriction, both signal plans", size=18, bold=True, color=C["grey"], name="sub")
    for sig, *cids in LOWER:
        y = AXY[sig]
        text(D, 0.6, y, 2.0, RH, "Balanced" if sig == "Balanced" else ["Arterial", "priority"], size=20, bold=True,
             color=C["navy"], anchor="m", name=f"siglab_{sig}")
        for cid, q in zip(cids, DEM):
            cell(D, cid, x=AXX[q] - CW / 2, y=y, state="winner")
    # brackets
    for k, (sig, a, b, lab) in enumerate((("Balanced", 720, 1200, None), ("Arterial", 1200, 1680, None))):
        y = AXY[sig] + RH / 2
        x1, x2 = AXX[a] + CW / 2 + 0.12, AXX[b] - CW / 2 - 0.12
        box(D, x1, y - 0.3, x2 - x1, 0.6, fill=C["teal_l"], line=C["teal"], lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
            radius=0.3, name=f"br_{sig}", at=k + 1, eff="wipe_left", dur=600)
        text(D, x1, y - 0.3, x2 - x1, 0.6, "SP → DTT switch", size=17, bold=True, color=C["teal_d"],
             align="c", anchor="m", name=f"brlab_{sig}", at=k + 1, delay=300)
    # axis
    y = 5.45
    line(D, 2.2, y, 11.8, y, C["grey2"], 1.5, name="axis")
    for q, x in AXX.items():
        line(D, x, y - 0.1, x, y + 0.1, C["grey2"], 1.5, name=f"tick{q}")
        text(D, x - 0.6, y + 0.12, 1.2, 0.35, f"{q:,}", size=18, bold=True, color=C["navy"], align="c", name=f"ticklab{q}")
    text(D, 2.2, y + 0.5, 9.6, 0.35, "scheduled primary demand (veh/h), three sampled levels", size=15, color=C["grey"],
         align="c", name="axis_lab")
    text(D, 0.6, 6.42, 12.1, 0.5, "Arterial priority moves the interval up in 3 of 4 restriction settings; "
         "the central restriction is the exception.", size=17,
         color=C["ink"], name="takeaway", at=2)


def s13(D):
    D.slide("s13", transition=("morph", 1000))
    header(D, 13, "Within-grid test: hold out one context at a time",
           src="Validation protocol: leave-one-context-out, 24 folds; fit on 23 contexts, score the held-out one.")
    grid_frame(D)
    hx, hy = cell_xy("D009")
    ty = 5.82
    box(D, hx - 0.04, hy - 0.04, CW + 0.08, RH + 0.08, line=C["teal"], lw=1.75, dash=MSO_LINE.DASH,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=RR, name="slot_D009")
    for cid in sorted(WIN):
        if cid == "D009":
            cell(D, cid, state="neutral", dots=True, move=(1, 0.0, ty - hy, 1000))
        else:
            cell(D, cid, state="neutral")
    # highlight tile for held-out
    text(D, hx + CW + 0.25, ty - 0.02, 3.6, 1.05, [[("held out: D009", {"bold": True, "color": C["teal_d"]})],
                                                [("its 3 replications stay together", {"size": 16, "color": C["grey"]})]],
         size=20, name="ho_lab", at=1, delay=700)
    text(D, 7.75, 5.8, 4.98, 1.1, [[("Fit on 23  →  choose for 1  →  repeat 24 times", {"bold": True})],
                                   [("New combination; its demand, restriction and signal plan each remain in training.",
                                     {"size": 16, "color": C["grey"]})]], size=19, color=C["navy"], name="protocol", at=2)
    for nm, (x, y, w, h) in (("hl_row", (0.5, hy - 0.05, 1.9, RH + 0.1)), ("hl_res", (GX0 - 0.05, 1.56, 2 * CW + CG + 0.1, 0.46)),
                             ("hl_sig", (GX0 - 0.05, 1.96, CW + 0.1, 0.38))):
        box(D, x, y, w, h, line=C["teal"], lw=1.75, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, name=nm, at=2)


def s14(D):
    D.slide("s14")
    header(D, 14, "Your turn: which policy would you activate?", src="Observed costs averaged over the three paired "
           "replications (archived run table). Model-predicted costs are not shown.")
    c = CTX["D009"]
    card(D, 0.6, 1.6, 3.9, 4.9, name="ctx_card")
    text(D, 0.85, 1.75, 3.5, 0.4, "Context D009", size=18, bold=True, color=C["grey"], name="ctx_id")
    for k, (a, b) in enumerate((("1,200 veh/h", "scheduled demand"), ("no restriction", "restriction"),
                                ("balanced timing", "signal plan"))):
        text(D, 0.85, 2.3 + k * 1.0, 3.5, 0.9, [[(a, {"bold": True, "size": 26, "color": C["navy"]})],
                                                [(b, {"size": 15, "color": C["grey"]})]], size=22, name=f"ctx_f{k}")
    text(D, 0.85, 5.45, 3.5, 0.9, "Pause and decide.", size=20, italic=True, color=C["teal_d"], name="prompt")
    # policy rows
    rows = {"SP": 2.1, "DTT": 3.45, "TECO10": 4.8}
    X0, SC = 6.95, 3.45   # bar origin x (in), inches per cost unit: 0..1.4 -> 4.83 in
    for pol, y in rows.items():
        sym(D, pol, 5.1, y + 0.3, 0.5, name=f"rsym_{pol}")
        text(D, 5.5, y + 0.05, 1.4, 0.5, pol, size=24, bold=True, color=POLCOL_D[pol], name=f"rlab_{pol}")
    # click 1: chosen by R2 and R4
    box(D, 4.7, rows["DTT"] - 0.12, 2.15, 0.84, line=C["teal"], lw=2.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3,
        name="choice_ring", at=1)
    text(D, 4.7, rows["DTT"] + 0.72, 2.15, 0.35, "R2 and R4 choose DTT", size=14, bold=True, color=C["teal_d"],
         align="c", name="choice_lab", at=1)
    # click 2: observed costs (together)
    line(D, X0, 1.95, X0, 5.75, C["grey2"], 1.25, name="bar_axis", at=2)
    for k, v in enumerate((0, 0.5, 1.0)):
        text(D, X0 + v * SC - 0.4, 5.78, 0.8, 0.3, f"{v:g}", size=13, color=C["grey"], align="c", name=f"bt{k}", at=2)
    text(D, X0, 6.08, 5.0, 0.3, "observed normalised cost (lower is better)", size=13, color=C["grey"], name="bar_title", at=2)
    for pol, y in rows.items():
        v = c["cost"][pol]
        box(D, X0, y + 0.08, v * SC, 0.48, fill=POLCOL[pol], name=f"bar_{pol}", at=2, eff="wipe_left", dur=700)
        text(D, X0 + v * SC + 0.12, y + 0.05, 1.3, 0.5, f5(v), size=22, bold=True, color=C["ink"], anchor="m",
             name=f"barval_{pol}", at=2, delay=400)
    # click 3: the regret gap
    xb = X0 + c["cost"]["TECO10"] * SC
    xd = X0 + c["cost"]["DTT"] * SC
    line(D, xb, 1.95, xb, 5.55, C["coral"], 1.25, dash=MSO_LINE.DASH, name="best_line", at=3)
    box(D, xb, rows["DTT"] + 0.08, xd - xb, 0.48, fill=C["coral"], name="regret_seg", at=3)
    gap = c["cost"]["DTT"] - c["cost"]["TECO10"]
    text(D, 8.2, 2.85, 4.5, 0.45, [[("regret ", {"bold": True}), (f"= {f5(c['cost']['DTT'])} − {f5(c['cost']['TECO10'])} = ", {}),
                                    (f"{gap:.5f}", {"bold": True})]], size=17, color=C["coral"], name="regret_lab", at=3)
    line(D, 10.35, 3.28, xd + 0.02, rows["DTT"] + 0.12, C["coral"], 1.25, name="regret_leader", at=3)
    text(D, 4.7, 6.5, 8.0, 0.4, "R2 can only choose SP or DTT. R4 could choose TECO10; its predictions led to DTT.",
         size=16, color=C["ink"], name="why", at=3)


def s15(D):
    D.slide("s15")
    header(D, 15, "Switching recovers most of the decision headroom",
           src=f"Mean regret over the 24 held-out contexts (normalised cost units). R2 gives the same value as R4.",
           backup_link="A3")
    base, top = 6.05, 1.85
    SC = (base - top) / 0.035
    # axis + grid
    for v in (0, 0.01, 0.02, 0.03):
        y = base - v * SC
        line(D, 1.25, y, 7.1, y, C["rule"] if v else C["grey2"], 1.0 if v else 1.5, name=f"g{v}")
        text(D, 0.45, y - 0.17, 0.7, 0.34, f"{v:.2f}" if v else "0", size=14, color=C["grey"], align="r", name=f"gl{v}")
    vals = [("R0", "Fixed DTT", "same policy everywhere", L["R0"]["mean"], C["dtt"], 1),
            ("R4", "Selector R4", "held-out context", L["R4"]["mean"], C["teal"], 2),
            ("R5", "Hindsight R5", "known only afterwards", 0.0, C["grey2"], None)]
    xs = [1.6, 3.5, 5.4]
    for (code, a, b, v, col, at), x in zip(vals, xs):
        if v > 0:
            box(D, x, base - v * SC, 1.3, v * SC, fill=col, name=f"vbar_{code}", at=at, eff="wipe_up", dur=800)
        text(D, x - 0.3, base - v * SC - 0.55, 1.9, 0.5, f5(v) if v else "0", size=24, bold=True, color=C["ink"],
             align="c", name=f"vval_{code}", at=at, delay=(500 if at else 0))
        text(D, x - 0.35, base + 0.1, 2.0, 0.65, [[(a, {"bold": True})], [(b, {"size": 13, "color": C["grey"]})]], size=17,
             color=C["navy"], align="c", name=f"vlab_{code}")
    # click 3: recovered bracket
    y_dtt = base - L["R0"]["mean"] * SC
    y_sel = base - L["R4"]["mean"] * SC
    line(D, xs[0] + 1.3, y_dtt, xs[1] + 1.5, y_dtt, C["teal"], 1.25, dash=MSO_LINE.DASH, name="guide", at=3)
    bracket_v(D, xs[1] + 1.45, y_dtt, y_sel, C["teal"], "rec_bracket", at=3, w=0.2)
    text(D, xs[1] + 1.75, (y_dtt + y_sel) / 2 - 0.5, 1.6, 1.0, [[("recovered", {"bold": True})], [(f"{f5(L['R0']['mean'])} → {f5(L['R4']['mean'])}", {"size": 13})]],
         size=15, color=C["teal_d"], anchor="m", name="rec_lab", at=3)
    text(D, 7.85, 1.9, 4.9, 1.2, f"{L['R4']['captured']:.1f}%", size=66, bold=True, font=HEAD, color=C["teal"],
         name="pct", at=3)
    text(D, 7.85, 3.05, 4.9, 0.5, "of decision headroom recovered", size=24, bold=True, color=C["navy"], name="pct_lab", at=3)
    text(D, 7.85, 3.6, 4.9, 0.4, f"({f5(L['R0']['mean'])} − {f5(L['R4']['mean'])}) / {f5(L['R0']['mean'])}", size=16,
         color=C["grey"], name="formula", at=3)
    text(D, 7.85, 4.25, 4.9, 0.5, [[(f"{L['R4']['lowest']} / 24", {"bold": True, "color": C["navy"]}),
                                    ("  lowest-cost choices", {})]], size=20, color=C["ink"], name="hits", at=3)
    text(D, 7.85, 4.95, 4.9, 1.1, "A share of decision headroom in normalised cost units, not a 79.9% cut in journey time "
         "or CO₂.", size=17, color=C["coral"], name="caveat", at=3)


def s16(D):
    D.slide("s16")
    header(D, 16, "The physical gain is real and modest",
           src="Selector R4 versus fixed DTT: means per measured primary-flow vehicle over the 24 held-out contexts. "
               "Bars start at zero.")
    panels = [("Mean journey time", f"−{PH['d_time']:.2f} s", f"−{PH['d_time_pct']:.2f}%", PH["dtt_time"], PH["sel_time"],
               "s", PH["hb_time"], None),
              ("Mean tailpipe CO₂", f"−{PH['d_co2']:.2f} g", f"−{PH['d_co2_pct']:.2f}%", PH["dtt_co2"], PH["sel_co2"],
               "g", PH["hb_co2"], 1)]
    for k, (t, d, pct, a, b, u, hb, at) in enumerate(panels):
        x = 0.6 + k * 6.2
        card(D, x, 1.6, 5.93, 4.95, name=f"pcard{k}", at=at)
        text(D, x + 0.35, 1.8, 5.2, 0.45, t, size=22, bold=True, color=C["navy"], name=f"pt{k}", at=at)
        text(D, x + 0.35, 2.3, 3.4, 1.0, d, size=54, bold=True, font=HEAD, color=C["teal"], name=f"pd{k}", at=at)
        text(D, x + 3.75, 2.55, 1.9, 0.6, pct, size=28, bold=True, color=C["teal_d"], name=f"pp{k}", at=at)
        vmax = a * 1.0
        bw = 3.4
        for j, (lab, v, col) in enumerate((("Fixed DTT", a, C["dtt"]), ("Selector R4", b, C["teal"]))):
            y = 3.75 + j * 0.85
            text(D, x + 0.35, y, 1.55, 0.5, lab, size=17, bold=True, color=C["ink"], anchor="m", name=f"pbl{k}{j}", at=at)
            box(D, x + 1.95, y + 0.07, v / vmax * bw, 0.36, fill=col, name=f"pb{k}{j}", at=at)
            unit = " s" if u == "s" else " g"
            text(D, x + 1.95 + v / vmax * bw - 1.65, y, 1.55, 0.5, f"{v:,.2f}{unit}", size=16, bold=True,
                 color=C["white"], align="r", anchor="m", name=f"pbv{k}{j}", at=at)
        text(D, x + 0.35, 5.6, 5.3, 0.8, f"hindsight bound {hb:,.2f}{' s' if u == 's' else ' g'} per vehicle", size=15,
             color=C["grey"], name=f"phb{k}", at=at)


def s17(D):
    D.slide("s17")
    header(D, 17, "The simple rule: one fitted demand split per signal plan",
           src="R2 fitted on training contexts; the same splits (960 and 1,440 veh/h) are selected in all 24 folds.",
           backup_link="A2")
    text(D, 0.6, 3.4, 1.6, 0.85, ["signal", "plan?"], size=20, bold=True, color=C["white"], fill=C["teal"],
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, align="c", anchor="m", name="root")
    X0, X1, D0, D1 = 3.95, 12.35, 600, 1800
    def X(q): return X0 + (q - D0) / (D1 - D0) * (X1 - X0)
    for k, (sig, split, at, y) in enumerate((("Balanced", 960, 1, 2.55), ("Arterial priority", 1440, 2, 5.05))):
        line(D, 2.2, 3.82, X0 - 0.08, y, C["teal"], 1.75, name=f"branch{k}", at=at)
        text(D, 2.3, (y - 0.62) if k == 0 else (y + 0.08), 1.6, 0.6 if k == 0 else 0.62,
             sig if k == 0 else ["Arterial", "priority"], size=17, bold=True, color=C["navy"], name=f"blab{k}", at=at,
             anchor=("b" if k == 0 else "t"), spacing=0.9)
        box(D, X0, y - 0.28, X(split) - X0, 0.56, fill=C["sp_l"], name=f"spband{k}", at=at, eff="wipe_left")
        box(D, X(split), y - 0.28, X1 - X(split), 0.56, fill=C["dtt_l"], name=f"dttband{k}", at=at, eff="wipe_left", delay=200)
        sym(D, "SP", X0 + 0.32, y, 0.3, name=f"bsp{k}", at=at)
        text(D, X0 + 0.55, y - 0.22, 1.6, 0.45, "SP", size=18, bold=True, color=C["sp_d"], anchor="m", name=f"bspl{k}", at=at)
        sym(D, "DTT", X1 - 0.95, y, 0.3, name=f"bdtt{k}", at=at)
        text(D, X1 - 0.72, y - 0.22, 0.75, 0.45, "DTT", size=18, bold=True, color=C["dtt_d"], anchor="m", name=f"bdttl{k}", at=at)
        line(D, X(split), y - 0.42, X(split), y + 0.42, C["teal"], 2.5, name=f"split{k}", at=at)
        text(D, X(split) - 1.2, y - 0.8, 2.4, 0.35, f"fitted split {split:,} veh/h", size=16, bold=True, color=C["teal_d"],
             align="c", name=f"splitlab{k}", at=at)
        for q in DEM:
            box(D, X(q) - 0.08, y + 0.36, 0.16, 0.16, fill=C["navy"], shape=MSO_SHAPE.OVAL, name=f"pt{k}_{q}", at=at)
            text(D, X(q) - 0.5, y + 0.52, 1.0, 0.3, f"{q:,}", size=15, color=C["navy"], align="c", name=f"ptl{k}_{q}", at=at)
    y = 5.05
    box(D, X(720) + 0.1, y - 0.36, X(1200) - X(720) - 0.2, 0.72, line=C["coral"], lw=2.0, dash=MSO_LINE.DASH,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, name="exception", at=2, delay=500)
    text(D, X(720) - 0.4, y + 0.86, 6.0, 0.35, "exception: central restriction, observed switch at 720–1,200",
         size=15, bold=True, color=C["coral"], name="exception_lab", at=2, delay=500)
    text(D, 0.6, 6.52, 12.1, 0.42, "Splits are fitted halfway between sampled levels: they are not observed thresholds.",
         size=18, italic=True, color=C["ink"], name="caveat")


def s18(D):
    D.slide("s18")
    header(D, 18, "Two numbers match the tree's decision cost",
           src="Rule ladder under leave-one-context-out. Lowest-cost choices count observed ties.", backup_link="A3")
    for k, (code, title, sub, pols) in enumerate((("R2", "Two fitted splits", "one demand split per signal plan", ["SP", "DTT"]),
                                                 ("R4", "Depth-3 regression tree", "predicts time and CO₂ per policy", ["SP", "DTT", "TECO10"]))):
        x = 0.6 + k * 6.25
        card(D, x, 1.6, 5.88, 1.5, name=f"mc{k}")
        text(D, x + 0.3, 1.75, 0.9, 0.55, code, size=22, bold=True, color=C["white"], fill=C["teal"],
             shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, align="c", anchor="m", name=f"mcode{k}")
        text(D, x + 1.35, 1.72, 4.4, 0.5, title, size=22, bold=True, color=C["navy"], name=f"mt{k}")
        text(D, x + 1.35, 2.22, 2.7, 0.7, sub, size=15, color=C["grey"], name=f"ms{k}")
        for j, pol in enumerate(pols):
            sym(D, pol, x + 4.25 + j * 0.55, 2.55, 0.36, name=f"mp{k}{pol}")
    rows = [("mean regret", f5(L["R2"]["mean"]), f5(L["R4"]["mean"]), 1),
            ("lowest-cost choices", f"{L['R2']['lowest']} / 24", f"{L['R4']['lowest']} / 24", 2)]
    for j, (lab, a, b, at) in enumerate(rows):
        y = 3.3 + j * 0.82
        text(D, 0.6, y, 5.88, 0.7, a, size=34, bold=True, color=C["ink"], align="c", anchor="m", name=f"rv{j}a", at=at)
        text(D, 6.85, y, 5.88, 0.7, b, size=34, bold=True, color=C["ink"], align="c", anchor="m", name=f"rv{j}b", at=at)
        text(D, 5.22, y + 0.12, 2.9, 0.46, lab, size=15, color=C["grey"], fill=C["tile"], shape=MSO_SHAPE.ROUNDED_RECTANGLE,
             radius=0.5, align="c", anchor="m", name=f"rl{j}", at=at)
    text(D, 3.5, 5.0, 6.33, 0.46, f"same observed cost in {N['R2_R4_equal_cost_contexts']} / 24 contexts", size=19,
         bold=True, color=C["teal_d"], fill=C["teal_l"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, align="c",
         anchor="m", name="equal_cost", at=1)
    miss = ", ".join(sorted(N["R4_misses"]))
    text(D, 0.6, 5.58, 12.1, 0.4, f"Both miss the same 3 contexts ({miss}), where TECO10 alone is lowest.", size=17,
         color=C["ink"], align="c", name="misses", at=2)
    diffs = sorted(N["R2_R4_name_differences"])
    text(D, 0.6, 6.08, 12.1, 0.8, [[(f"Different names, same cost, in 3 tied contexts ({', '.join(diffs)}): ", {"bold": True}),
                                    ("R2 names SP, R4 names TECO10.", {})]], size=17,
         color=C["navy"], align="c", name="namediff", at=3)


def s19(D):
    D.slide("s19")
    header(D, 19, "A harder test: hold out an entire demand level",
           src="Demand-level transfer: fit on two demand levels, choose for every context of the third (3 folds).")
    grid_frame(D, skip_rows=(1680,))
    y3 = GY0 + 2 * (RH + RG)
    dy = 5.82 - y3
    box(D, 0.5, y3 - 0.04, 12.3, RH + 0.08, line=C["coral"], lw=1.75, dash=MSO_LINE.DASH,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1, name="vacated")
    text(D, 2.45, y3, 9.8, RH, "not in training: fit on 720 and 1,200 veh/h (16 contexts)", size=20, bold=True,
         color=C["coral"], align="c", anchor="m", name="vacated_lab", at=1, delay=600)
    for cid in sorted(WIN):
        q = CTX[cid]["demand"]
        if q == 1680:
            cell(D, cid, state="neutral", move=(1, 0.0, dy, 1000), prefix="ho_")
        else:
            cell(D, cid, state="neutral", prefix="tr_")
    text(D, 0.6, y3 + 0.22, 1.75, 0.6, [[("1,680", {"bold": True, "size": 24}), ("  veh/h", {"size": 16, "color": C["grey"]})]],
         size=22, color=C["coral"], name="rowlab_moving", move=(1, 0.0, dy, 1000))
    text(D, 0.6, 6.47, 1.8, 0.3, "unseen level", size=13, bold=True, color=C["coral"], name="unseen", at=1, delay=800)


def hbars(D, rows, vmax, ticks, X0=5.35, X1=11.4, y0=1.8, step=1.25):
    SC = (X1 - X0) / vmax
    yb = y0 + len(rows) * step - 0.15
    for t in ticks:                      # grid first, so bars and values sit on top
        x = X0 + t * SC
        text(D, x - 0.4, yb + 0.05, 0.8, 0.3, f"{t:g}", size=13, color=C["grey"], align="c", name=f"ht{t}")
        if t:
            line(D, x, y0 - 0.1, x, yb, C["rule"], 0.75, name=f"hg{t}")
    line(D, X0, y0 - 0.1, X0, yb, C["grey2"], 1.5, name="haxis")
    text(D, X0, yb + 0.35, X1 - X0, 0.3, "mean regret (normalised cost units)", size=13, color=C["grey"], align="c",
         name="hax_lab")
    for k, (lab, desc, v, col, at) in enumerate(rows):
        y = y0 + k * step
        text(D, 0.6, y, 4.6, 1.0, [[(lab, {"bold": True, "color": C["navy"]})], [(desc, {"size": 15, "color": C["grey"]})]],
             size=20, name=f"hl{k}", at=at)
        if v > 0:
            box(D, X0, y + 0.12, v * SC, 0.62, fill=col, name=f"hb{k}", at=at, eff="wipe_left", dur=800)
        text(D, X0 + v * SC + 0.15, y + 0.1, 1.5, 0.65, f5(v) if v else "0", size=26, bold=True, color=C["ink"],
             anchor="m", name=f"hv{k}", at=at, delay=(500 if at else 0))


def s20(D):
    D.slide("s20")
    header(D, 20, "At an unseen high demand, the tree loses to fixed DTT",
           src="1,680 veh/h fold: 8 held-out contexts. Fixed-policy comparators are defined exactly as labelled.")
    f = LODO["1680"]
    hbars(D, [("Named fixed DTT", "best fixed policy on the full benchmark", f["dtt"], C["dtt"], None),
              ("Tree selector R4", "fitted on 720 and 1,200 veh/h only", f["tree"], C["teal"], 1),
              (f"Fixed {f['fold_sbs']}", "best fixed policy on the two training levels", f["fold_sbs_regret"], C["teco"], 2)],
          vmax=0.6, ticks=(0, 0.2, 0.4, 0.6))
    text(D, 0.6, 6.3, 12.1, 0.6, [[("DTT is lowest in all 8 held-out contexts. ", {"bold": True}),
                                     (f"Beyond the highest demand it has seen, R4 chooses TECO10 in {f['n_teco10']} of 8.", {})]],
         size=18, color=C["ink"], name="takeaway", at=1, delay=600)


def s21(D):
    D.slide("s21")
    header(D, 21, "Pooled over the three demand holdouts", src="Mean over 24 held-out contexts, three folds "
           "(720, 1,200, 1,680 veh/h held out in turn). Per-fold values in A4.", backup_link="A4")
    hbars(D, [("Named fixed DTT", "best fixed policy on the full benchmark, named with hindsight", LODOP["dtt"], C["dtt"], None),
              ("Tree selector R4", "fitted without the held-out level", LODOP["tree"], C["teal"], 1),
              ("Fixed policy fitted in each fold", "best on the training levels: DTT, DTT, TECO10", LODOP["fold_sbs"], C["grey2"], 1)],
          vmax=0.25, ticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25))
    text(D, 0.6, 6.3, 12.1, 0.6, "The tree beats the fixed policy the training levels would pick, and trails the fixed "
         "policy named with hindsight.", size=18, bold=True, color=C["navy"], name="takeaway", at=1, delay=600)


def s22(D):
    D.slide("s22")
    header(D, 22, "What transfers to another network", src="Discussion and limitations.", backup_link="A6")
    card(D, 0.6, 1.6, 6.0, 4.6, name="left")
    text(D, 0.9, 1.75, 5.4, 0.5, "Reusable procedure", size=24, bold=True, color=C["teal_d"], name="lt")
    steps = ["Define contexts known before the episode", "Score each policy on time and CO₂",
             "Measure regret against a strong fixed policy and hindsight",
             "Test new combinations and new regimes"]
    for k, s_ in enumerate(steps):
        y = 2.45 + k * 0.92
        text(D, 0.9, y, 0.55, 0.55, str(k + 1), size=20, bold=True, color=C["white"], fill=C["teal"],
             shape=MSO_SHAPE.OVAL, align="c", anchor="m", name=f"n{k}")
        text(D, 1.65, y - 0.05, 4.8, 0.85, s_, size=20, color=C["ink"], anchor="m", name=f"st{k}")
    card(D, 6.85, 1.6, 5.88, 4.6, fill=C["tile"], name="right")
    text(D, 7.15, 1.75, 5.4, 0.5, "Re-estimate on each network", size=24, bold=True, color=C["navy"], name="rt")
    items = [("Switch intervals", "here 720–1,200 or 1,200–1,680 veh/h"), ("Fitted splits", "here 960 and 1,440 veh/h"),
             ("Size of the gain", "here 79.9% of headroom, 13.00 s per vehicle"), ("The strong fixed policy", "here DTT")]
    for k, (a, b) in enumerate(items):
        y = 2.45 + k * 0.92
        sym_shape = box(D, 7.15, y + 0.12, 0.32, 0.32, fill=C["navy"], shape=MSO_SHAPE.DIAMOND, name=f"d{k}")
        text(D, 7.7, y - 0.03, 4.9, 0.85, [[(a, {"bold": True})], [(b, {"size": 15, "color": C["grey"]})]], size=20,
             color=C["ink"], name=f"it{k}")
    text(D, 0.6, 6.4, 12.1, 0.45, "Scope:  one synthetic network  ·  one primary OD  ·  three demand levels  ·  three paired seeds",
         size=18, bold=True, color=C["navy"], align="c", name="scope")


def s23(D):
    D.slide("s23")
    header(D, 23, "A selector comes with a tested operating range",
           src="Practical implication drawn from the transfer results. The fallback was not simulated in this study.",
           backup_link="A6")
    X0, X1, QM = 1.5, 12.3, 2400
    def X(q): return X0 + q / QM * (X1 - X0)
    y = 4.35
    line(D, X0, y, X1, y, C["grey2"], 1.5, arrow=True, name="axis")
    for q in (0, 600, 1800, 2400):
        text(D, X(q) - 0.45, y + 0.14, 0.9, 0.3, f"{q:,}", size=13, color=C["grey2"], align="c", name=f"tk{q}")
    text(D, X0, y + 0.82, X1 - X0, 0.35, "scheduled primary demand (veh/h)", size=15, color=C["grey"], align="c", name="axlab")
    text(D, 0.6, 1.62, 4.0, 0.4, "Selector, as evaluated", size=20, bold=True, color=C["teal_d"], name="sel_row")
    text(D, X(720), 2.25, X(1680) - X(720), 0.75, [[("tested at three levels", {"bold": True})],
                                                  [("between them: interpolated, not observed", {"size": 14})]],
         size=17, color=C["white"], fill=C["teal"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25, align="c", anchor="m",
         name="tested_band")
    for nm, a, b in (("below", 0, 720), ("above", 1680, 2400)):
        text(D, X(a) + 0.08, 2.4, X(b) - X(a) - 0.16, 0.45, "not tested", size=15, color=C["grey"], align="c",
             anchor="m", fill=C["tile"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, name=f"nt_{nm}")
    for q in DEM:
        line(D, X(q), 3.0, X(q), y - 0.18, C["teal"], 1.25, dash=MSO_LINE.DASH, name=f"tl{q}")
        box(D, X(q) - 0.16, y - 0.16, 0.32, 0.32, fill=C["teal"], shape=MSO_SHAPE.OVAL, name=f"pt{q}")
        text(D, X(q) - 0.6, y + 0.4, 1.2, 0.35, f"{q:,}", size=17, bold=True, color=C["navy"], align="c", name=f"ql{q}")
    # click 1: fallback proposal
    text(D, 0.6, 5.42, 4.0, 0.4, "Proposed fallback", size=20, bold=True, color=C["dtt_d"], name="fb_row", at=1)
    for nm, a, b in (("lo", 0, 720), ("hi", 1680, 2400)):
        text(D, X(a) + 0.08, 5.95, X(b) - X(a) - 0.16, 0.55, "fixed reference policy", size=16, bold=True,
             color=C["dtt_d"], fill=C["dtt_l"], line=C["dtt"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4,
             align="c", anchor="m", name=f"fb_{nm}", at=1)
    text(D, X(720) + 0.1, 5.85, X(1680) - X(720) - 0.2, 0.9, "Outside the tested range, fall back to a fixed policy: "
         "an implication to validate, not a tested intervention.", size=16, color=C["ink"], align="c", anchor="m",
         name="fb_text", at=1)


def s24(D):
    D.slide("s24", dark=True)
    header(D, 24, None)
    network(D, **NET_DARK)
    nd = NET_DARK
    text(D, 0.6, 0.64, 6.2, 1.1, "The preferred policy depends on the regime", size=32, bold=True, font=HEAD,
         color=C["d_text"], name="title")
    pts = [("Complementary: ", "SP at 720 veh/h, DTT at 1,680 veh/h, a mixed middle level."),
           ("Valuable inside the grid: ", "two fitted splits recover 79.9% of the decision headroom."),
           ("Unproven beyond it: ", "at an unseen 1,680 veh/h, the tree lost to fixed DTT.")]
    for k, (a, b) in enumerate(pts):
        text(D, 0.6, 2.0 + k * 1.05, 5.6, 1.0, [[(a, {"bold": True, "color": C["d_teal"]}), (b, {})]], size=20,
             color=C["d_text"], name=f"take{k}")
    text(D, 0.6, 5.2, 5.6, 0.6, "Test the next regime before trusting a selector there.", size=21, italic=True, bold=True,
         font=HEAD, color=C["d_text"], name="close")
    for lab, y, pol in (("720 veh/h  →  SP", nd["rows"][0] - 0.75, "SP"), ("1,680 veh/h  →  DTT", nd["rows"][2] + 0.4, "DTT")):
        sym(D, pol, nd["cols"][0] - 0.1, y + 0.2, 0.3, dark=True, name=f"endsym_{pol}")
        text(D, nd["cols"][0] + 0.15, y, 3.5, 0.4, lab, size=17, bold=True, color=C["d_text"], name=f"endlab_{pol}")
    text(D, 6.5, 6.05, 6.2, 0.35, "Thank you  ·  questions welcome", size=20, bold=True, color=C["d_teal"], align="r",
         name="thanks")
    for j in range(6):
        c = f"A{j+1}"
        t = text(D, 8.95 + j * 0.63, 6.55, 0.55, 0.34, c, size=13, bold=True, color=C["navy"], fill=C["d_teal"],
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4, align="c", anchor="m", name=f"nav_{c}")
        D.link(t, c)
    text(D, 0.6, 6.55, 7.0, 0.34, "One synthetic network · one primary OD · three demand levels · three seeds", size=13,
         color=C["d_muted"], name="scope")


# ------------------------------------------------------------------ backups
def tiles(D, items, y0=1.95, cols=3, w=3.95, h=2.25, gap=0.14, size=15):
    for k, (a, b) in enumerate(items):
        x = 0.6 + (k % cols) * (w + gap)
        y = y0 + (k // cols) * (h + gap)
        card(D, x, y, w, h, name=f"tile{k}")
        text(D, x + 0.22, y + 0.15, w - 0.4, 0.4, a, size=18, bold=True, color=C["teal_d"], name=f"tt{k}")
        text(D, x + 0.22, y + 0.6, w - 0.4, h - 0.7, b, size=size, color=C["ink"], name=f"tb{k}")


def a1(D):
    D.slide("A1")
    bheader(D, "A1", "Design, paired traffic and fair comparison", "Is the comparison between the policies fair?", 7)
    tiles(D, [("Identical conditions", "Same network, demand manifest, signal plan, fleet and catalogue of 29 legal routes "
               "for every configuration."),
              ("Paired seeds", "Seeds 8101–8103: the same exogenous traffic manifest in every configuration. Routing "
               "can change realised movements and entry delays."),
              ("All runs kept", "432 of 432 runs completed and retained; none missing, discarded or rerun."),
              ("Measurement cohort", "Primary-flow vehicles requested 600–2,400 s, followed to arrival. Journey time "
               "includes entry delay; CO₂ is in-network tailpipe."),
              ("Observation timing", "DTT and TECO estimates use the last complete 60-s interval: no future information."),
              ("Routing behaviour", "Demand scheduled, restriction announced, plan known. One route at departure, no "
               "en-route rerouting, full compliance.")], size=17)
    text(D, 3.4, 7.03, 9.3, 0.3, "Source: benchmark design and settings; archived run table (432 runs).", size=11,
         color=C["grey2"], name="footer_source")


def a2(D):
    D.slide("A2")
    bheader(D, "A2", "Complete regime map, brackets, ties and uncertainty",
            "How sure are you about where the preference switches?", 12)
    cw, ch, x0, y0, g = 0.56, 0.6, 1.45, 2.3, 0.04
    for k, r in enumerate(RES):
        text(D, x0 + 2 * k * (cw + g), 1.92, 2 * cw + g, 0.3, RES_LAB[r] if r != "None" else "None", size=13, bold=True,
             color=C["navy"], align="c", name=f"mr{r}")
    for qi, q in enumerate(DEM):
        text(D, 0.6, y0 + qi * (ch + 0.06) + 0.13, 0.8, 0.35, f"{q:,}", size=15, bold=True, color=C["navy"], name=f"mq{q}")
        for r in RES:
            for s in SIG:
                cid = ctx_id(q, r, s)
                i = (int(cid[1:]) - 1) % 8
                x, y = x0 + i * (cw + g), y0 + qi * (ch + 0.06)
                pol = WIN[cid][0]
                box(D, x, y, cw, ch, fill=POLCOL_L[pol], line=POLCOL[pol], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15,
                    name=f"mc_{cid}")
                sym(D, pol, x + cw / 2, y + ch / 2, 0.25, name=f"ms_{cid}")
                if cid in TIES:
                    sym(D, "TECO10", x + cw - 0.11, y + 0.11, 0.15, outline=C["white"], name=f"mt_{cid}")
                if not MARG[cid]["resolved"]:
                    box(D, x - 0.03, y - 0.03, cw + 0.06, ch + 0.06, line=C["coral"], lw=1.75, dash=MSO_LINE.DASH,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, name=f"mu_{cid}")
    for i in range(8):
        text(D, x0 + i * (cw + g), y0 + 3 * (ch + 0.06), cw, 0.28, "Bal." if i % 2 == 0 else "Art.", size=11,
             color=C["grey"], align="c", name=f"msig{i}")
    text(D, 0.6, 4.72, 5.6, 0.3, "D001 … D024 run left to right, top to bottom", size=12, color=C["grey2"], name="morder")
    X0, X1 = 7.8, 12.4
    def X(q): return X0 + (q - 720) / 960 * (X1 - X0)
    text(D, 6.55, 1.92, 6.2, 0.3, "Observed SP → DTT switch interval", size=15, bold=True, color=C["navy"], name="bt")
    k = 0
    for r in RES:
        for s in SIG:
            b = N["brackets"][f"{s}|{r}"]
            y = 2.35 + k * 0.4
            text(D, 6.4, y - 0.04, 1.3, 0.32, f"{RES_LAB[r] if r != 'None' else 'None'} · {s[:3]}.", size=12,
                 color=C["ink"], align="r", name=f"bl{k}")
            line(D, X0, y + 0.13, X1, y + 0.13, C["rule"], 0.75, name=f"bg{k}")
            a_, b_ = b["bracket"]
            box(D, X(a_), y + 0.02, X(b_) - X(a_), 0.22, fill=(C["teal"] if b["endpoints_resolved"] else C["teal_l"]),
                line=(None if b["endpoints_resolved"] else C["coral"]), lw=1.5, dash=(None if b["endpoints_resolved"] else MSO_LINE.DASH),
                name=f"bb{k}")
            k += 1
    for q in DEM:
        line(D, X(q), 2.28, X(q), 5.55, C["rule"], 0.75, dash=MSO_LINE.DASH, name=f"bql{q}")
        text(D, X(q) - 0.4, 5.6, 0.8, 0.3, f"{q:,}", size=12, color=C["grey"], align="c", name=f"bq{q}")
    text(D, 0.6, 5.1, 5.6, 1.8, [f"Ties: SP = TECO10 in {len(TIES)} contexts ({', '.join(sorted(TIES))}), all arterial priority.",
                                 "Dashed outline: |SP–DTT margin| ≤ 2 SE over 3 paired seeds (D005, D014). A descriptive "
                                 "rule, not a significance test."], size=14, color=C["ink"], after=4, name="notes_l")
    text(D, 6.55, 6.0, 6.2, 0.85, f"8 intervals, each 480 veh/h wide. {N['n_brackets_fully_resolved']} of 8 are resolved at "
         "both ends; the 2 central-restriction intervals (dashed) have one unresolved end.", size=14, color=C["ink"],
         name="notes_r")


def a3(D):
    D.slide("A3")
    bheader(D, "A3", "All six selection methods", "If two splits are enough, why fit a tree at all?", 18)
    rows = [["Method", "Definition", "Choices", "Mean regret", "Max regret", "Lowest-cost", "Headroom"]]
    defs = {"R0": "Best fixed policy from the training contexts (DTT)", "R1": "One demand split, both plans",
            "R2": "One demand split per signal plan", "R3": "Regression tree, depth 1",
            "R4": "Regression tree, depth 3, min. leaf 2", "R5": "Best observed policy (hindsight)"}
    chs = {"R0": "1, fixed", "R1": "SP, DTT", "R2": "SP, DTT", "R3": "SP, DTT, TECO10", "R4": "SP, DTT, TECO10",
           "R5": "SP, DTT, TECO10"}
    for k in ("R0", "R1", "R2", "R3", "R4", "R5"):
        v = L[k]
        rows.append([k, defs[k], chs[k], f5(v["mean"]) if v["mean"] else "0", f5(v["max"]) if v["max"] else "0",
                     f"{v['lowest']} / 24", "—" if k == "R0" else f"{v['captured']:.1f}%"])
    tb = D.s.shapes.add_table(len(rows), 7, D.prs.slide_width * 0 + 548640, int(1.95 * 914400), int(12.13 * 914400),
                              int(3.4 * 914400)).table
    widths = [0.95, 4.35, 1.9, 1.3, 1.25, 1.2, 1.18]
    for j, wv in enumerate(widths):
        tb.columns[j].width = int(wv * 914400)
    from pptx.util import Pt
    from pptlib import rgb
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            cl = tb.cell(i, j)
            cl.text = val
            p = cl.text_frame.paragraphs[0]
            p.runs[0].font.size = Pt(15 if i else 14)
            p.runs[0].font.bold = (i == 0) or (r[0] in ("R2", "R4") and j in (0, 3))
            p.runs[0].font.name = BODY
            p.runs[0].font.color.rgb = rgb(C["white"] if i == 0 else C["ink"])
            cl.fill.solid()
            cl.fill.fore_color.rgb = rgb(C["navy"] if i == 0 else (C["teal_l"] if r[0] in ("R2", "R4") else
                                                                   (C["white"] if i % 2 else C["tile"])))
            cl.margin_left = cl.margin_right = 91440
    tiles(D, [("Capacity adds nothing here", "Beyond one split per signal plan, extra depth changes no decision cost on this grid."),
              ("Prediction versus decision", f"R4 held-out mean absolute error {N['mae_time']:.1f} s and {N['mae_co2']:.1f} g, "
               f"yet {L['R4']['lowest']} of 24 lowest-cost choices."),
              ("Misses and tied names", "Both rules miss D009, D011, D014 (TECO10 alone lowest). Names differ in D010, D012, "
               "D016 (SP = TECO10).")], y0=5.45, h=1.42, size=14)


def a4(D):
    D.slide("A4")
    bheader(D, "A4", "Demand-level transfer: folds, baselines and provenance",
            "What exactly goes wrong when a demand level is missing?", 21)
    rows = [["Held-out level", "Named fixed DTT", "Tree selector R4", "Fixed policy fitted in the fold"]]
    for q in ("720", "1200", "1680"):
        f = LODO[q]
        rows.append([f"{int(q):,} veh/h", f5(f["dtt"]) if f["dtt"] else "0", f5(f["tree"]),
                     f"{f5(f['fold_sbs_regret'])} ({f['fold_sbs']})"])
    rows.append(["Pooled", f5(LODOP["dtt"]), f5(LODOP["tree"]), f5(LODOP["fold_sbs"])])
    tb = D.s.shapes.add_table(len(rows), 4, 548640, int(1.95 * 914400), int(7.2 * 914400), int(2.5 * 914400)).table
    from pptx.util import Pt
    from pptlib import rgb
    for j, wv in enumerate((1.75, 1.6, 1.7, 2.15)):
        tb.columns[j].width = int(wv * 914400)
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            cl = tb.cell(i, j); cl.text = val
            run = cl.text_frame.paragraphs[0].runs[0]
            run.font.size = Pt(15); run.font.name = BODY; run.font.bold = (i == 0 or i == len(rows) - 1)
            run.font.color.rgb = rgb(C["white"] if i == 0 else C["ink"])
            cl.fill.solid(); cl.fill.fore_color.rgb = rgb(C["navy"] if i == 0 else (C["tile"] if i % 2 == 0 else C["white"]))
    text(D, 8.05, 1.95, 4.68, 2.5, [[("Two fixed baselines", {"bold": True, "color": C["teal_d"], "size": 17})],
                                    "Named DTT is the best fixed policy on the full benchmark: a retrospective choice.",
                                    "The fold-fitted policy is chosen from the training levels only: DTT, DTT, TECO10."],
         size=15, color=C["ink"], after=5, name="baselines")
    text(D, 0.6, 4.65, 12.13, 2.2, [[("Input-scaling sensitivity. ", {"bold": True, "color": C["coral"]}),
                                     ("Demand entered in veh/s (reconstruction) or in thousands of veh/h (archived analysis "
                                      "script) gives identical results. Raw veh/h gives 0.27864 in the 1,200 fold and 0.15059 "
                                      "pooled.", {})],
                                    [("Why. ", {"bold": True, "color": C["coral"]}),
                                     ("With 720 and 1,680 in training, the fitted split is their midpoint, 1,200: the held-out "
                                      "level sits exactly on it, so the side it falls on is decided by numerical rounding.", {})],
                                    [("Provenance. ", {"bold": True, "color": C["coral"]}),
                                     ("Recomputed from the archived run table with the archived script; its results file keeps "
                                      "fold choices, not predicted costs. An earlier archive lists the original CV code and "
                                      "predictions as unavailable. Records do not establish when the unit was chosen.", {})]],
         size=15, color=C["ink"], after=6, name="sensitivity")


def a5(D):
    D.slide("A5")
    bheader(D, "A5", "Weights, criteria and the emission estimator",
            "Do journey time and CO₂ really pull in different directions here?", 8)
    text(D, 0.6, 1.95, 12.13, 0.6, "cost = ½ × mean journey time ÷ 542.844 s  +  ½ × mean tailpipe CO₂ ÷ 1,263.515 g",
         size=19, bold=True, color=C["navy"], fill=C["tile"], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, align="c",
         anchor="m", name="formula")
    tiles(D, [("Weight sensitivity", "Time weight from 0 to 1: 78.1% to 81.7% of headroom recovered; no selector decision "
               "changes; the hindsight winner changes in one context (D011)."),
              ("Criteria are nearly collinear", "Within a context, journey time and CO₂ correlate at 0.96 across the three "
               "policies. Adding stopped time as a third criterion changes 2 of 24 preferred policies."),
              ("Emission estimator", "Average error acceptable (WAPE 14.71%, bias −0.32%), but in a separate 232-run "
               "route probe the lowest-estimated route was best in only 3 of 8 panels."),
              ], y0=2.8, h=2.6, size=16)
    text(D, 0.6, 5.6, 12.13, 1.2, ["Pure eco-routing (ECO) matched SP in 21 of 24 contexts and failed the route-ordering "
                                   "screen (mean selection loss 21.62% against a 10% criterion): it is kept as a diagnostic, "
                                   "outside the portfolio.", "Replacing mean time by the 95th percentile changes 2 of 24 "
                                   "preferred policies; adding route distance changes none."], size=15, color=C["ink"],
         after=4, name="eco")


def a6(D):
    D.slide("A6")
    bheader(D, "A6", "Generalisation limits and next validation experiments", "Would these results hold on a real network?", 23)
    card(D, 0.6, 1.95, 5.95, 4.85, name="lc")
    text(D, 0.85, 2.05, 5.5, 0.45, "What this benchmark is", size=19, bold=True, color=C["teal_d"], name="lt")
    text(D, 0.85, 2.55, 5.5, 4.1, ["One synthetic 3 × 4 signalised mesh, one primary OD, 29 legal routes",
                                   "Three demand levels, 480 veh/h apart; three paired seeds",
                                   "Homogeneous fleet (HBEFA3, petrol Euro 4 passenger car)",
                                   "Routing at departure, full compliance, announced restriction",
                                   "Headline values concern measured primary-flow vehicles",
                                   "Seed-block check (context and seed held out): 60.8%, 67.7%, 90.2% of headroom"],
         size=17, color=C["ink"], after=8, name="lb")
    card(D, 6.78, 1.95, 5.95, 4.85, fill=C["tile"], name="rc")
    text(D, 7.03, 2.05, 5.5, 0.45, "Next validation experiments", size=19, bold=True, color=C["navy"], name="rt")
    text(D, 7.03, 2.55, 5.5, 4.1, ["A finer demand grid: two intermediate levels = 144 extra runs on this network",
                                   "A calibrated network with several OD pairs and its own contexts",
                                   "The same procedure: score, regret, held-out contexts and held-out regimes",
                                   "Partial compliance and en-route rerouting",
                                   "A declared operating range, with the fallback simulated outside it"],
         size=17, color=C["ink"], after=8, name="rb")


ORDER = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21,
         s22, s23, s24, a1, a2, a3, a4, a5, a6]
LABELS = [f"s{i:02d}" for i in range(1, 25)] + [f"A{i}" for i in range(1, 7)]
SECTION_LIST = [("Question", ["s01", "s02", "s03", "s04"]), ("Benchmark", ["s05", "s06", "s07", "s08", "s09"]),
                ("Regimes", ["s10", "s11", "s12"]), ("Decision value", ["s13", "s14", "s15", "s16", "s17", "s18"]),
                ("Transfer", ["s19", "s20", "s21"]), ("Conclusion", ["s22", "s23", "s24"]),
                ("Questions (A1–A6)", ["A1", "A2", "A3", "A4", "A5", "A6"])]
SHORT = ["s01", "s02", "s03", "s04", "s06", "s10", "s11", "s12", "s13", "s14", "s15", "s18", "s20", "s23", "s24"]
