"""Build TORS26_Conference_15min_Creative.pptx from TORS26_Conference_15min_Revisee_v2.pptx (copy, edited in place).
    python3 scripts/build_creative.py [--only 2,5,22]      (--only: mock-up build of selected scenes)
Every E5 number is asserted against tors26_extension_intermediate_demand/results/."""
import csv, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from pptx import Presentation
from lib import *          # noqa: F401,F403
import notes as NOTES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(os.path.dirname(ROOT), "tors26_extension_intermediate_demand", "results")
SRC = os.environ.get("TORS_SRC") or os.path.join(ROOT, "work", "v2.pptx")
OUT = os.environ.get("TORS_OUT") or os.path.join(ROOT, "build", "TORS26_Conference_15min_Creative.pptx")
ONLY = None
if "--only" in sys.argv:
    ONLY = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    OUT = os.path.join(ROOT, "build", "mockup.pptx")

# ------------------------------------------------------------------ E5 numbers (checked)
S = json.load(open(os.path.join(EXT, "summary.json")))
REG = {k: S["all_16"][k]["mean_regret"] for k in ("fixed", "R2", "R4_full", "simple_rule3")}
assert (round(REG["fixed"], 5), round(REG["R2"], 5), round(REG["R4_full"], 5)) == (0.04977, 0.01298, 0.00995)
assert REG["simple_rule3"] == REG["R4_full"] and S["all_16"]["agreement_simple_vs_R4_full"] == 16
SPT = S["sp_minus_teco10_by_context"]
assert sum(1 for v in SPT.values() if v["mean_dJ"] == 0) == 6
assert round(SPT["E006"]["mean_dJ"], 3) == -0.054 and round(SPT["E014"]["mean_dJ"], 3) == 0.102
SEEDS = {}
for r in csv.DictReader(open(os.path.join(EXT, "paired_sp_teco10.csv"))):
    SEEDS.setdefault(r["context"], []).append(float(r["dJ_SP_minus_TECO10"]))
assert all(v < 0 for v in SEEDS["E006"]) and all(v > 0 for v in SEEDS["E014"])
CT = list(csv.DictReader(open(os.path.join(EXT, "context_table.csv"))))
BYQ = {q: {k: sum(float(c["regret_" + k]) for c in CT if c["demand"] == q) / 8 for k in ("fixed", "R2", "R4_full")}
       for q in ("1080", "1320")}
assert all(BYQ[q]["R2"] < BYQ[q]["fixed"] for q in BYQ)          # frozen R2 beats fixed DTT at both demands
E014 = next(c for c in CT if c["context"] == "E014")
assert E014["best"] == "DTT" and E014["choice_R2"] == "SP"           # central restriction, 1,320: DTT leads, R2 picks SP
M = json.load(open(os.path.join(EXT, "sp_dtt_margins_intermediate.json")))
assert all(M["Arterial|C|1320"]["signs"]) and M["Arterial|C|1320"]["resolved"]

prs = Presentation(SRC)
SL = list(prs.slides)
assert len(SL) == 25
do = lambda n: ONLY is None or n in ONLY

# ------------------------------------------------------------------ global: titles, tabs, sections
FONT = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf", 1000)
TITLES = {9: "Same traffic draws for every configuration", 11: "Three decision rules and a hindsight floor",
          18: "Two thresholds match the tree in the grid", 20: "At 1,680 veh/h, hindsight DTT beats the tree",
          21: "The tree beats the training-chosen policy", 22: "Frozen selectors hold at two new demands"}
TITLE_PT = {}
for i, s in enumerate(SL, 1):
    if not has(s, "title") or i in (1, 25):
        continue
    t = sh(s, "title")
    if i in TITLES:
        runs = t.text_frame.paragraphs[0].runs
        runs[0].text = TITLES[i]
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
    txt = t.text_frame.text
    pt = next(p for p in (44, 42, 40) if FONT.getlength(txt) / 1000 * p / 72 <= 11.9)
    if i == 2:
        pt = 48
    set_size(t, pt)
    for r in t.text_frame.paragraphs[0].runs:          # keep the CO2 subscript run at the same size
        pass
    TITLE_PT[i] = pt
    geom(t, top=0.60, height=0.92)
for s in SL:
    for x in s.shapes:
        if x.name.startswith("nav_tab"):
            r = x.text_frame.paragraphs[0].runs[0]
            if r.text == "Unseen demand":
                r.text = "Validation"
            r.font.size = Emu(15 * 12700)
            if "active" not in x.name:
                r.font.color.rgb = RGBColor.from_string(NAVTXT)
pxml = prs.part._element
for sec in pxml.iter("{http://schemas.microsoft.com/office/powerpoint/2010/main}section"):
    if sec.get("name") == "Unseen demand":
        sec.set("name", "Validation")


# ------------------------------------------------------------------ slide 02: outline as a vertical avenue
def pictogram(s, k, ix, iy, z):
    """Draw pictogram k (1..6) inside the icon square at (ix, iy), size z. Returns the shapes."""
    out, cx, cy = [], ix + z / 2, iy + z / 2
    if k == 1:      # two routes between O and D
        o, d = (ix + 0.17, cy + 0.10), (ix + z - 0.17, cy + 0.10)
        out.append(line(s, "!!od", o[0], o[1], d[0], d[1], NAVY, 22225))
        out.append(poly(s, "ico1_routeB", [(o[0], o[1]), (o[0] + 0.08, cy - 0.17), (d[0] - 0.08, cy - 0.17), (d[0], d[1])],
                        TEAL, 22225))
        for nm, (px, py), lab in (("!!O", o, "O"), ("!!D", d, "D")):
            t = text(s, nm, px - 0.09, py - 0.09, 0.18, 0.18, [[(lab, 6, WHITE, True)]], align="ctr", anchor="ctr",
                     fill=TEAL, prst="ellipse")
            out.append(t)
    elif k == 2:    # simulation grid
        c = 0.15
        for r_ in range(3):
            for q in range(3):
                hi = (r_, q) == (1, 0)
                out.append(shape(s, f"ico2_c{r_}{q}", ix + 0.13 + q * (c + 0.04), iy + 0.13 + r_ * (c + 0.04), c, c,
                                 "roundRect", fill=TEAL if hi else PANEL, line=None if hi else GRID, lw=6350, adj=20000))
    elif k == 3:    # fork: where SP gives way to DTT
        j = (cx, cy + 0.05)
        out.append(line(s, "ico3_stem", cx, iy + z - 0.12, j[0], j[1], NAVY, 22225))
        out.append(line(s, "ico3_l", j[0], j[1], ix + 0.20, iy + 0.22, SPC, 22225))
        out.append(line(s, "ico3_r", j[0], j[1], ix + z - 0.20, iy + 0.22, AMBER, 22225))
        out.append(shape(s, "ico3_sp", ix + 0.12, iy + 0.12, 0.16, 0.16, "ellipse", fill=SPC))
        out.append(shape(s, "ico3_dtt", ix + z - 0.29, iy + 0.11, 0.18, 0.16, "triangle", fill=AMBER))
        out.append(shape(s, "ico3_node", j[0] - 0.05, j[1] - 0.05, 0.10, 0.10, "ellipse", fill=WHITE, line=NAVY, lw=12700))
    elif k == 4:    # gap between two scores
        b = iy + z - 0.13
        out.append(shape(s, "ico4_a", ix + 0.15, iy + 0.16, 0.17, b - iy - 0.16, fill=AMBER))
        out.append(shape(s, "ico4_b", ix + 0.40, b - 0.15, 0.17, 0.15, fill=TEAL))
        out.append(line(s, "ico4_gap", ix + 0.64, iy + 0.16, ix + 0.64, b - 0.15, CORAL, 15875, head="arrow", tail="arrow"))
        out.append(line(s, "ico4_base", ix + 0.10, b, ix + z - 0.10, b, NAVY, 12700))
    elif k == 5:    # two tested demand points
        y = cy + 0.06
        out.append(line(s, "ico5_ax", ix + 0.10, y, ix + z - 0.10, y, NAVY, 12700))
        for j, f in enumerate((0.2, 0.5, 0.8)):
            out.append(shape(s, f"ico5_s{j}", ix + f * z - 0.045, y - 0.045, 0.09, 0.09, "ellipse", fill=NAVY))
        for j, f in enumerate((0.35, 0.65)):
            out.append(shape(s, f"ico5_t{j}", ix + f * z - 0.075, y - 0.075, 0.15, 0.15, "ellipse", fill=WHITE,
                             line=TEAL, lw=19050))
        out.append(poly(s, "ico5_chk", [(cx - 0.12, iy + 0.20), (cx - 0.04, iy + 0.27), (cx + 0.12, iy + 0.12)], TEAL, 19050))
    elif k == 6:    # destination reached
        px = ix + 0.30
        out.append(line(s, "ico6_pole", px, iy + 0.12, px, iy + z - 0.16, NAVY, 19050))
        out.append(poly(s, "ico6_flag", [(px, iy + 0.12), (px + 0.30, iy + 0.21), (px, iy + 0.30)], TEAL, 6350,
                        fill=TEAL, closed=True))
        out.append(shape(s, "ico6_d", px - 0.14, iy + z - 0.24, 0.28, 0.14, "ellipse", fill=TEAL_L, line=TEAL, lw=9525))
    return out


def slide02():
    s = SL[1]
    for x in list(s.shapes):
        if x.name not in ("title", "slide_number"):
            remove(x)
    t = sh(s, "title")
    geom(t, left=0.60, top=0.30, width=12.13, height=0.90)
    t.text_frame.paragraphs[0].alignment = 2       # centre
    AX, Y0, DY = 6.665, 1.95, 0.80
    LEVELS = [("Motivation", "slides 03–05"), ("Study design", "slides 06–11"), ("When to switch", "slides 12–14"),
              ("Value of switching", "slides 15–18"), ("Validation", "slides 19–23"), ("Conclusion", "slide 24")]
    road = shape(s, "avenue", AX - 0.17, 1.40, 0.34, 5.15, "roundRect", fill="E2E6E1", adj=50000)
    lane = line(s, "avenue_lane", AX, 1.55, AX, 6.40, WHITE, 19050, dash="dash")
    Z, BR, NR = 0.80, 0.95, 0.21
    groups = [[], []]
    for k, (name, rng) in enumerate(LEVELS, 1):
        y = Y0 + (k - 1) * DY
        left = k % 2 == 1
        node = text(s, f"node{k}", AX - NR, y - NR, 2 * NR, 2 * NR, [[(str(k), 13, TEAL, True)]], align="ctr",
                    anchor="ctr", fill=WHITE, line=TEAL, prst="ellipse", lw=25400)
        if left:
            bx0, bx1 = AX - NR, AX - NR - BR
            ix = bx1 - Z
            lab = text(s, f"lab{k}", 0.70, y - 0.40, ix - 0.22 - 0.70, 0.80,
                       [[(name, 24, NAVY, True)], [(rng, 14, GREY)]], align="r", anchor="ctr")
            wipe = "wipe_r"
        else:
            bx0, bx1 = AX + NR, AX + NR + BR
            ix = bx1
            lab = text(s, f"lab{k}", ix + Z + 0.22, y - 0.40, 12.63 - (ix + Z + 0.22), 0.80,
                       [[(name, 24, NAVY, True)], [(rng, 14, GREY)]], align="l", anchor="ctr")
            wipe = "wipe_l"
        br = line(s, f"branch{k}", bx0, y, bx1, y, TEAL, 28575, cap="flat")
        frame = shape(s, "!!MotivationIcon" if k == 1 else f"icon{k}", ix, y - Z / 2, Z, Z, "roundRect", fill=WHITE,
                      line=TEAL, lw=25400, adj=16000)
        pic = pictogram(s, k, ix, y - Z / 2, Z)
        g = groups[0 if k <= 3 else 1]
        g.append((br, wipe, 0, 300))
        g.append((node, "zoom", 0, 300))
        g.append((lab, "fade", 100, 300))
        if k > 1:          # the Motivation icon arrives by Morph from the cover (O, D and the O-D line)
            g.append((frame, "zoom", 50, 300))
            g += [(x, "fade", 120, 250) for x in pic]
    for x in (s.shapes[-1],):
        pass
    # node circles on top of the lane
    set_timing(s, [{"auto": True, "stages": [[(road, "wipe_t", 0, 350), (lane, "wipe_t", 0, 350)], groups[0], groups[1]]}])
    set_morph(s, 900)


# ------------------------------------------------------------------ slide 03: Morph target and congestion zone
def slide03():
    s = SL[2]
    first = sh(s, "n3_h00")
    shape(s, "!!MotivationIcon", 0.45, 1.60, 7.62, 3.12, "roundRect", fill=WHITE, line=GRID, lw=12700, adj=5000,
          before=first)
    text(s, "schematic_tag", 6.30, 4.40, 1.65, 0.28, [[("schematic", 12, LGREY, False, True)]], align="r")
    ra = sh(s, "routeA")
    zones = []
    for j, (x0, x1) in enumerate(((2.68, 3.52), (4.28, 5.12))):
        z = shape(s, f"congestion{j}", x0, 3.10, x1 - x0, 0.40, "roundRect", fill=CORAL_L, adj=50000, before=ra)
        zones.append(z)
        clone_anim(s, sh(s, "queue0_0"), z)
    lab = text(s, "congestion_lab", 2.55, 3.52, 2.70, 0.30, [[("queues and repeated stops", 13, CORAL, False, True)]],
               align="l")
    clone_anim(s, sh(s, "queue0_0"), lab)
    set_morph(s, 1000)


# ------------------------------------------------------------------ slide 05: a light bulb made of a road network
def slide05():
    s = SL[4]
    for x in list(s.shapes):
        if not (x.name.startswith("nav_") or x.name in ("title", "footer_source", "slide_number")):
            remove(x)
    set_paras(sh(s, "footer_source"), ["Schematic. The study evaluates the choice of policy; the routing policies "
                                       "themselves are not modified."])
    text(s, "xie", 0.60, 1.58, 12.13, 0.40, [[("Xie et al. (2014): ", 17, TEAL, True),
                                              ("the better route-choice model depends on the signal-control system.",
                                               17, INK)]])
    for nm, x, w, t in (("h_in", 0.60, 2.60, "KNOWN BEFORE THE EPISODE"), ("h_out", 7.05, 2.10, "ONE POLICY"),
                        ("h_route", 9.45, 3.28, "AT EACH DEPARTURE")):
        text(s, nm, x, 2.10, w, 0.30, [[(t, 13, GREY, True)]], align="l")
    # bulb network
    CX, CY, R = 5.20, 3.38, 1.12
    angs = [-58 + i * (296 / 9) for i in range(10)]          # around the glass, open at the bottom
    pts = [(CX + R * math.cos(math.radians(a)), CY - R * math.sin(math.radians(a))) for a in angs]
    neckL, neckR = (CX - 0.40, CY + 1.30), (CX + 0.40, CY + 1.30)
    ring = [neckR] + pts + [neckL]
    net = []
    for j in range(len(ring) - 1):
        net.append(line(s, f"bulb_e{j}", *ring[j], *ring[j + 1], LGREY, 15875))
    inner = [(CX - 0.55, CY - 0.62), (CX, CY - 0.82), (CX + 0.55, CY - 0.62)]
    for j, p in enumerate(inner):
        net.append(line(s, f"bulb_s{j}", p[0], p[1], p[0], CY - 0.30, LGREY, 12700))
        net.append(line(s, f"bulb_r{j}", *p, *pts[[7, 5, 2][j]], LGREY, 12700))
    net.append(line(s, "bulb_ci", inner[0][0], inner[0][1], inner[2][0], inner[2][1], LGREY, 12700))
    for j, p in enumerate(pts + inner + [neckL, neckR]):
        net.append(shape(s, f"bulb_n{j}", p[0] - 0.065, p[1] - 0.065, 0.13, 0.13, "ellipse", fill=WHITE, line=TEAL,
                         lw=15875))
    for j in range(3):
        net.append(shape(s, f"bulb_base{j}", CX - 0.36 + j * 0.04, CY + 1.40 + j * 0.15, 0.72 - j * 0.08, 0.10,
                         "roundRect", fill=LGREY, adj=50000))
    hub = text(s, "selector", CX - 0.80, CY - 0.30, 1.60, 0.62, [[("Policy selector", 17, WHITE, True)]], align="ctr",
               anchor="ctr", fill=TEAL, prst="roundRect", adj=30000)
    # inputs (click 1)
    c1 = []
    ins = (("Demand", CY - 0.80), ("Restriction", CY), ("Signal plan", CY + 0.80))
    for j, (lab, y) in enumerate(ins):
        pill = text(s, f"in{j}", 0.60, y - 0.28, 2.45, 0.56, [[(lab, 20, NAVY, True)]], align="ctr", anchor="ctr",
                    fill=WHITE, line=TEAL, prst="roundRect", lw=19050, adj=50000)
        con = poly(s, f"in_con{j}", [(3.05, y), (3.55, y), (3.55, CY), (CX - 0.80, CY)] if j != 1 else
                   [(3.05, y), (CX - 0.80, y)], TEAL, 22225, tail="triangle")
        c1 += [(pill, "fade", j * 80, 400), (con, "wipe_l", 150 + j * 80, 450)]
    # outputs (static, dimmed later) and the chosen one (click 2)
    OX = 7.20
    outs = (("SP", 2.62, "ellipse", SPC, SP_L), ("DTT", 3.38, "triangle", AMBER, AMBER_L), ("TECO10", 4.14, "diamond",
                                                                                           TECOC, TECO_L))
    dim, chosen = [], []
    for nm, y, prst, col, light in outs:
        line(s, f"out_br_{nm}", CX + 0.80, CY, 6.70, CY, LGREY, 15875) if nm == "DTT" else \
            poly(s, f"out_br_{nm}", [(CX + 0.80, CY), (6.55, CY), (6.55, y), (OX - 0.08, y)], LGREY, 15875)
        shape(s, f"opt_{nm}", OX, y - 0.21, 0.42, 0.42 if prst != "triangle" else 0.38, prst, fill=col)
        text(s, f"optlab_{nm}", OX + 0.55, y - 0.24, 1.40, 0.48, [[(nm, 20, col if nm != "DTT" else AMBER_D, True)]],
             anchor="ctr")
        if nm != "DTT":
            dim.append(shape(s, f"dim_{nm}", OX - 0.12, y - 0.32, 2.00, 0.64, "rect", fill=BG, alpha=62))
    ring_ = shape(s, "chosen_ring", OX - 0.14, 3.38 - 0.36, 2.05, 0.72, "roundRect", fill=None, line=TEAL, lw=31750,
                  adj=40000)
    br = line(s, "chosen_branch", CX + 0.80, CY, OX - 0.10, CY, AMBER, 41275, tail="triangle")
    # route at departure
    O, D = (9.60, 3.70), (12.45, 3.70)
    xs, ys = (10.30, 11.05, 11.80), (3.05, 3.70, 4.35)
    for r_, y in enumerate(ys):
        line(s, f"rt_h{r_}", xs[0], y, xs[-1], y, GRID, 15875)
    for q, x in enumerate(xs):
        line(s, f"rt_v{q}", x, ys[0], x, ys[-1], GRID, 15875)
    line(s, "rt_od", O[0], O[1], D[0], D[1], GRID, 15875)
    for q, x in enumerate(xs):
        for r_, y in enumerate(ys):
            shape(s, f"rt_j{q}{r_}", x - 0.06, y - 0.06, 0.12, 0.12, "ellipse", fill=WHITE, line=LGREY, lw=12700)
    route = poly(s, "route_dtt", [O, (xs[0], O[1]), (xs[0], ys[0]), (xs[2], ys[0]), (xs[2], O[1]), D], AMBER, 44450)
    for nm, (px, py) in (("rt_O", O), ("rt_D", D)):
        text(s, nm, px - 0.20, py - 0.20, 0.40, 0.40, [[(nm[-1], 15, WHITE, True)]], align="ctr", anchor="ctr",
             fill=TEAL, prst="ellipse")
    veh = shape(s, "vehicle", O[0] + 0.24, O[1] - 0.10, 0.34, 0.20, "roundRect", fill=NAVY, line=WHITE, lw=12700, adj=35000)
    # captions
    cap1 = text(s, "cap1", 0.60, 5.42, 6.20, 0.70, [[("1  ", 20, TEAL, True), ("Before the episode, ", 19, NAVY, True),
                                                       ("the operator selects one policy from what is known.", 17, INK)]])
    cap2 = text(s, "cap2", 7.05, 5.42, 5.68, 0.70, [[("2  ", 20, TEAL, True), ("At departure, ", 19, NAVY, True),
                                                       ("that policy assigns each vehicle its route.", 17, INK)]])
    text(s, "study", 0.60, 6.38, 12.13, 0.40,
         [[("This study: ", 15, TEAL, True), ("compare the same policies under controlled conditions · measure the gain "
                                               "over one fixed policy · test transfer to new demands", 15, GREY)]])
    c2a = [(ring_, "zoom", 0, 400), (br, "wipe_l", 0, 500)] + [(d, "fade", 100, 400) for d in dim]
    c2b = [(route, "wipe_l", 0, 900), (veh, "fade", 0, 300), (cap2, "fade", 300, 400)]
    set_timing(s, [{"stages": [c1 + [(cap1, "fade", 300, 400)]]}, {"stages": [c2a, c2b]}])


# ------------------------------------------------------------------ slide 22: E5 validation in two steps
def slide22():
    s = SL[21]
    for x in list(s.shapes):
        if not (x.name.startswith("nav_") or x.name in ("title", "footer_source", "slide_number")):
            remove(x)
    set_paras(sh(s, "footer_source"), ["E5: 1,080 and 1,320 veh/h × 4 restrictions × 2 signal plans × SP, DTT, TECO10 × "
                                       "seeds 8201–8203; selectors fixed on the 24 original contexts before any new run."])
    text(s, "val_sub", 0.60, 1.58, 12.13, 0.40,
         [[("Two more demands on the same network: ", 18, INK), ("16 new contexts, 144 runs, new seeds, selectors frozen",
                                                                 18, TEAL, True)]])
    # ---- left: mean regret (click 1)
    text(s, "reg_head", 0.60, 2.10, 5.90, 0.40, [[("Mean regret, 16 new contexts", 20, NAVY, True)]])
    X0, K = 2.95, 50.0
    rows = [("Fixed DTT", "lowest cost in 8 of 16", REG["fixed"], AMBER),
            ("R2", "lowest cost in 14 of 16", REG["R2"], TEAL),
            ("R4 = 3-policy rule", "lowest cost in 13 of 16", REG["R4_full"], NAVY)]
    base = line(s, "reg_axis", X0, 2.62, X0, 4.70, LGREY, 19050)
    c1 = [(base, "fade", 0, 300)]
    for k, (lab, sub, v, col) in enumerate(rows):
        y = 2.72 + k * 0.66
        l_ = text(s, f"rl{k}", 0.60, y - 0.04, 2.25, 0.62, [[(lab, 18, NAVY, True)], [(sub, 13, GREY)]], align="r",
                  spc=88)
        b = shape(s, f"rb{k}", X0, y + 0.02, v * K, 0.46, fill=col)
        val = text(s, f"rv{k}", X0 + v * K + 0.10, y - 0.02, 1.30, 0.54, [[(f"{v:.5f}", 21, INK, True)]], anchor="ctr")
        c1 += [(l_, "fade", k * 120, 300), (b, "wipe_l", k * 120, 600), (val, "fade", 400 + k * 120, 300)]
    badge = text(s, "same16", 0.60, 4.78, 5.95, 0.50, [[("16 / 16 ", 18, TEAL, True),
                                                         ("decisions identical: R4 and the simple rule", 16, INK)]],
                 align="ctr", anchor="ctr", fill=TEAL_L, prst="roundRect", adj=50000)
    c1.append((badge, "fade", 800, 400))
    # ---- right: SP - TECO10 under arterial priority (ties static, central restriction on click 2)
    text(s, "gap_head", 6.95, 2.10, 5.80, 0.40, [[("SP vs TECO10, arterial priority", 20, NAVY, True)]])
    XL, XR, VMIN, VMAX = 8.30, 12.55, -0.10, 0.15
    XG = lambda v: XL + (v - VMIN) / (VMAX - VMIN) * (XR - XL)
    c2 = []
    for k, (q, cid) in enumerate(((1080, "E006"), (1320, "E014"))):
        yc = 3.05 + k * 1.10
        text(s, f"gl{k}", 6.95, yc - 0.22, 1.30, 0.44, [[(f"{q:,}", 19, NAVY, True), (" veh/h", 13, GREY)]],
             anchor="ctr")
        line(s, f"gr{k}", XL, yc, XR, yc, GRID, 12700)
        for v in (-0.1, 0.1):
            line(s, f"gg{k}_{v}", XG(v), yc - 0.20, XG(v), yc + 0.20, GRID, 9525, dash="dash")
        line(s, f"g0_{k}", XG(0), yc - 0.24, XG(0), yc + 0.24, LGREY, 15875)
        shape(s, f"gtie{k}", XG(0) - 0.14, yc - 0.14, 0.28, 0.28, "ellipse", fill=GREY, line=WHITE, lw=19050)
        text(s, f"gtl{k}", XG(0) - 0.80, yc - 0.52, 1.60, 0.28, [[("3 exact ties", 14, GREY)]], align="ctr")
        m = SPT[cid]["mean_dJ"]
        lo, hi = XG(min(SEEDS[cid])), XG(max(SEEDS[cid]))
        band = shape(s, f"cband{k}", lo - 0.20, yc - 0.22, hi - lo + 0.40, 0.44, "roundRect", fill=CORAL_L, adj=50000)
        dots = [shape(s, f"gs{k}_{j}", XG(v) - 0.09, yc - 0.09, 0.18, 0.18, "ellipse", fill=CORAL, line=WHITE, lw=9525)
                for j, v in enumerate(sorted(SEEDS[cid]))]
        mk = line(s, f"gm{k}", XG(m), yc - 0.26, XG(m), yc + 0.26, CORAL, 34925)
        desc = (f"central: SP better in 3 of 3 seeds ({m:+.3f})" if m < 0 else
                f"central: TECO10 better in 3 of 3 ({m:+.3f}); DTT best").replace("-", "−")
        dl = text(s, f"gml{k}", XL - 0.10, yc + 0.27, XR - XL + 0.20, 0.32, [[(desc, 15, CORAL, True)]],
                  align="l" if m < 0 else "r")
        c2 += [(band, "fade", 0, 300)] + [(d, "zoom", 150 + j * 100, 300) for j, d in enumerate(dots)] + \
              [(mk, "fade", 500, 300), (dl, "fade", 500, 400)]
    for v in (-0.1, 0.0, 0.1):
        text(s, f"gt{v}", XG(v) - 0.45, 4.78, 0.90, 0.30, [[(f"{v:+.1f}".replace("-", "−") if v else "0", 14, GREY)]],
             align="ctr")
    text(s, "gax", XL - 0.40, 5.06, XR - XL + 0.80, 0.30,
         [[("← SP better   ", 14, SPC, True), ("J(SP) − J(TECO10)", 14, GREY), ("   TECO10 better →", 14, TECOC, True)]],
         align="ctr")
    # ---- bottom take-aways
    tl = text(s, "take0", 0.60, 5.62, 5.95, 1.18,
              [[("Frozen R2 beat fixed DTT at both demands", 18, NAVY, True)],
               [(f"1,080: {BYQ['1080']['R2']:.4f} vs {BYQ['1080']['fixed']:.4f} · 1,320: {BYQ['1320']['R2']:.4f} vs "
                 f"{BYQ['1320']['fixed']:.4f}", 16, INK)]], fill=WHITE, line=GRID, prst="roundRect", adj=12000,
              ins=0.22, tins=0.12)
    tr = text(s, "take1", 6.80, 5.62, 5.93, 1.18,
              [[("TECO10 adds little", 18, NAVY, True)],
               [("6 of 8 exact ties with SP; it changes the outcome only under the central restriction", 16, INK)]],
              fill=PANEL, line=GRID, prst="roundRect", adj=12000, ins=0.22, tins=0.12)
    c1.append((tl, "fade", 900, 400))
    c2.append((tr, "fade", 800, 400))
    set_timing(s, [{"stages": [c1]}, {"stages": [c2]}])


for n, f in ((2, slide02), (3, slide03), (5, slide05), (22, slide22)):
    if do(n):
        f()

if ONLY is None:
    import scenes_rest
    scenes_rest.apply(SL, prs, REG, SPT, SEEDS, BYQ)
    NOTES.apply(SL)
prs.save(OUT)
print("saved", OUT, "titles:", TITLE_PT)
