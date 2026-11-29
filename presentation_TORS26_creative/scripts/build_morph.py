"""Build TORS26_Conference_15min_Morph_Avance.pptx from TORS26_Conference_15min_Creative.pptx (copy, edited in place).
New Morph pairs 05->06, 13->14, 19->20, 22->23; motion paths on 03, 05, 24; scenes 09, 11, 13, 14, 16, 17, 19, 20,
22, 23, 24 reworked. Every E5 number is asserted against tors26_extension_intermediate_demand/results/."""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from pptx import Presentation
from lib import *          # noqa: F401,F403
import notes as N
import notes_morph as NM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(os.path.dirname(ROOT), "tors26_extension_intermediate_demand", "results")
SRC = os.environ.get("TORS_SRC") or os.path.join(ROOT, "TORS26_Conference_15min_Creative.pptx")
OUT = os.environ.get("TORS_OUT") or os.path.join(ROOT, "build", "TORS26_Conference_15min_Morph_Avance.pptx")

S = json.load(open(os.path.join(EXT, "summary.json")))
REG = {k: S["all_16"][k]["mean_regret"] for k in ("fixed", "R2", "R4_full", "simple_rule3")}
LOW = {k: S["all_16"][k]["lowest_cost"] for k in ("fixed", "R2", "R4_full", "R4_SP_DTT")}
assert (round(REG["fixed"], 5), round(REG["R2"], 5), round(REG["R4_full"], 5)) == (0.04977, 0.01298, 0.00995)
assert REG["simple_rule3"] == REG["R4_full"] and S["all_16"]["agreement_simple_vs_R4_full"] == 16
assert (LOW["R2"], LOW["R4_full"]) == (14, 13) and S["all_16"]["R4_SP_DTT"]["mean_regret"] == S["all_16"]["R2"]["mean_regret"]
SPT = S["sp_minus_teco10_by_context"]
assert sum(1 for k, v in SPT.items() if v["mean_dJ"] == 0) == 6
SEEDS = {}
for r in csv.DictReader(open(os.path.join(EXT, "paired_sp_teco10.csv"))):
    SEEDS.setdefault(r["context"], []).append(float(r["dJ_SP_minus_TECO10"]))
assert all(v < 0 for v in SEEDS["E006"]) and all(v > 0 for v in SEEDS["E014"])
assert round(SPT["E006"]["mean_dJ"], 3) == -0.054 and round(SPT["E014"]["mean_dJ"], 3) == 0.102
CT = list(csv.DictReader(open(os.path.join(EXT, "context_table.csv"))))
assert sum(c["choice_R2"] == c["choice_R4_SP_DTT"] for c in CT) == 16
BYQ = {q: {k: sum(float(c["regret_" + k]) for c in CT if c["demand"] == q) / 8 for k in ("fixed", "R2")}
       for q in ("1080", "1320")}
assert [round(BYQ[q][k], 4) for q in ("1080", "1320") for k in ("R2", "fixed")] == [0.0031, 0.0558, 0.0228, 0.0438]
E014 = next(c for c in CT if c["context"] == "E014")
assert E014["best"] == "DTT" and E014["choice_R2"] == "SP" and E014["demand"] == "1320" and E014["restr"] == "C"

prs = Presentation(SRC)
SL = list(prs.slides)
assert len(SL) == 25
FONT = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf", 1000)


from build_morph_like import LIKE


def groups_without(slide, names):
    gs = read_effects(slide, like=LIKE)
    for g in gs:
        g["stages"] = [[e for e in st if e[0].name not in names] for st in g["stages"]]
        g["stages"] = [st for st in g["stages"] if st]
    return [g for g in gs if g["stages"]]


def effects_of(gs):
    return {e[0].name: e for g in gs for st in g["stages"] for e in st}


# ------------------------------------------------------------------ 03: two vehicles follow the two routes
def s03():
    s = SL[2]
    gs = read_effects(s)
    vA = shape(s, "veh_A", 1.40 - 0.15, 3.30 - 0.09, 0.30, 0.18, "roundRect", fill=NAVY, line=WHITE, lw=12700, adj=35000)
    vB = shape(s, "veh_B", 1.95 - 0.09, 2.80 - 0.15, 0.18, 0.30, "roundRect", fill=TEAL, line=WHITE, lw=12700, adj=35000)
    pathB = [(0, 0), (0, -0.60), (4.80, -0.60), (4.80, 0.50), (5.35, 0.50)]
    race = [(vA, "fade", 0, 200), (vB, "fade", 0, 200),
            (vA, ("path", [(0, 0), (2.00, 0)]), 200, 900), (vA, ("path", [(2.00, 0), (3.60, 0)]), 1550, 700),
            (vA, ("path", [(3.60, 0), (5.85, 0)]), 2700, 900), (vB, ("path", pathB), 200, 2600)]
    gs[2]["stages"] = [race] + gs[2]["stages"]
    set_timing(s, gs)


# ------------------------------------------------------------------ 05 -> 06: the assignment mini-network grows
def s05_06():
    s5, s6 = SL[4], SL[5]
    gone = [x for x in s5.shapes if x.name.startswith("rt_") or x.name in ("route_dtt", "vehicle")]
    gs = groups_without(s5, {x.name for x in gone})
    for x in gone:
        remove(x)
    k, OX, OY = 0.33, 9.55, 3.70
    M = lambda x, y: (OX + (x - 0.95) * k, OY + (y - 3.80) * k)
    net6 = [x for x in s6.shapes if x.name.startswith(("n5_h", "n5_v", "n5_od", "n5_j", "n5_node"))]
    for x in net6:
        nm = "!!" + x.name
        L, T, W, H = x.left / E, x.top / E, x.width / E, x.height / E
        if x.name.startswith(("n5_h", "n5_v", "n5_od")):
            a, b = M(L, T), M(L + W, T + H)
            line(s5, nm, *a, *b, GRID, 15875)
        elif x.name.startswith("n5_j"):
            c = M(L + W / 2, T + H / 2)
            shape(s5, nm, c[0] - 0.06, c[1] - 0.06, 0.12, 0.12, "ellipse", fill=WHITE, line=LGREY, lw=12700)
        rename(x, nm)
    cols = [M(x, 3.80)[0] for x in (2.05, 4.35, 6.65, 8.95)]
    top, mid = M(0, 2.55)[1], OY
    D = M(10.05, 3.80)
    route = poly(s5, "route_dtt", [(OX, mid), (cols[0], mid), (cols[0], top), (cols[3], top), (cols[3], mid), D],
                 AMBER, 44450)
    for nm, (px, py), lab in (("!!n5_nodeO", (OX, OY), "O"), ("!!n5_nodeD", D, "D")):
        text(s5, nm, px - 0.20, py - 0.20, 0.40, 0.40, [[(lab, 15, WHITE, True)]], align="ctr", anchor="ctr",
             fill=TEAL, prst="ellipse")
    vx = OX + 0.30
    veh = shape(s5, "vehicle", vx - 0.15, mid - 0.09, 0.30, 0.18, "roundRect", fill=NAVY, line=WHITE, lw=12700,
                adj=35000)
    vpath = [(0, 0), (cols[0] - vx, 0), (cols[0] - vx, top - mid), (cols[3] - vx, top - mid), (cols[3] - vx, 0),
             (D[0] - 0.32 - vx, 0)]
    text(s5, "illus_tag", 9.45, 4.30, 3.30, 0.28, [[("illustrative route, not simulation output", 12, LGREY, False,
                                                     True)]], align="ctr")
    for r in sh(s5, "cap2").text_frame.paragraphs[0].runs:
        if r.text.startswith("At departure"):
            r.text = "At each departure, "
    # click 2: light DTT, then trace the route, then the vehicle follows it
    g2 = gs[1]["stages"]
    g2.insert(1, [(route, "wipe_l", 0, 800)])
    g2.insert(2, [(veh, "fade", 0, 150), (veh, ("path", vpath), 100, 1500)])
    set_timing(s5, gs)
    set_morph(s6, 1100)


# ------------------------------------------------------------------ 09: card -> 3 policies -> sensitivity -> seeds
def s09():
    s = SL[8]
    E_ = effects_of(read_effects(s))
    pol, oth = ["SP", "DTT", "TECO10"], ["TECO05", "TECO15", "ECO"]
    box = lambda nm, d: [(sh(s, p + nm), "fade", d, 300) for p in ("cfg_", "cfgsym_", "cfglab_") if has(s, p + nm)]
    c1 = [(sh(s, "g_Deci"), "fade", 0, 300)]
    for k, nm in enumerate(pol):
        c1 += [(sh(s, "cx_" + nm), "wipe_l", k * 100, 350)] + box(nm, 150 + k * 100)
    c2 = [(sh(s, "g_Allo"), "fade", 0, 300), (sh(s, "g_Diag"), "fade", 0, 300)]
    for k, nm in enumerate(oth):
        c2 += [(sh(s, "cx_" + nm), "wipe_l", k * 100, 350)] + box(nm, 150 + k * 100)
    c3 = [(sh(s, "seed_head"), "fade", 0, 300)]
    for k, nm in enumerate(pol + oth):
        c3 += [(sh(s, "sx_" + nm), "wipe_l", k * 60, 250)]
        c3 += [(sh(s, f"seed_{nm}_{j}"), "zoom", 150 + k * 60 + j * 60, 250) for j in range(3)]
    c3 += [(sh(s, "pair_card"), "fade", 300, 400), (sh(s, "pair_text"), "fade", 300, 400)]
    set_timing(s, [{"stages": [c1]}, {"stages": [c2]}, {"stages": [c3, [(sh(s, "cases"), "fade", 0, 400)]]}])
    assert E_  # existing sequence read


# ------------------------------------------------------------------ 11: four airy rows, read left to right
def s11():
    s = SL[10]
    for x in list(s.shapes):
        if not (x.name.startswith("nav_") or x.name in ("title", "footer_source", "slide_number")):
            remove(x)
    set_paras(sh(s, "footer_source"), ["R0, R2 and R4 use pre-episode information only and are fitted per fold. "
                                       "R2 picks SP at or below its threshold, DTT above."])
    for nm, x, w, t in (("h_in", 1.75, 3.30, "INPUTS"), ("h_dec", 5.55, 4.10, "DECISION"),
                        ("h_out", 10.05, 2.70, "PORTFOLIO")):
        text(s, nm, x, 1.62, w, 0.30, [[(t, 14, GREY, True)]])
    rows = [("R0", "best training costs", "Fixed baseline", "best training policy, every context", ["DTT"], 2.45),
            ("R2", "signal plan · demand", "Two fitted thresholds", "960 or 1,440 veh/h by signal plan", ["SP", "DTT"],
             3.48),
            ("R4", "demand · restriction · signal plan", "Regression tree, depth 3", "lowest predicted cost",
             ["SP", "DTT", "TECO10"], 4.51),
            ("R5", "observed costs", "Hindsight", "lowest observed cost, known only afterwards", ["SP", "DTT", "TECO10"],
             5.92)]
    SYM = {"SP": ("ellipse", SPC), "DTT": ("triangle", AMBER), "TECO10": ("diamond", TECOC)}
    shape(s, "eval_frame", 0.45, 5.22, 12.43, 1.46, "roundRect", fill=PANEL, line=LGREY, lw=12700, dash="dash",
          adj=10000)
    text(s, "eval_lab", 0.62, 5.26, 9.0, 0.28, [[("RETROSPECTIVE EVALUATION · not a selector: it sees the observed costs",
                                                  12, GREY, True)]])
    for code, inp, dec, sub, port, y in rows:
        fill = GREY if code == "R5" else TEAL
        text(s, f"code_{code}", 0.60, y - 0.32, 0.90, 0.64, [[(code, 20, WHITE, True)]], align="ctr", anchor="ctr",
             fill=fill, prst="roundRect", adj=25000)
        text(s, f"in_{code}", 1.75, y - 0.27, 3.30, 0.54, [[(inp, 16, NAVY)]], align="ctr", anchor="ctr", fill=WHITE,
             line=GRID, prst="roundRect", adj=50000)
        line(s, f"ia_{code}", 5.10, y, 5.45, y, LGREY, 19050, tail="triangle")
        text(s, f"m_{code}", 5.55, y - 0.38, 4.10, 0.76, [[(dec, 18, NAVY, True)], [(sub, 15, INK)]], anchor="ctr",
             fill=WHITE, line=fill, prst="roundRect", lw=19050, adj=14000, ins=0.15)
        line(s, f"oa_{code}", 9.70, y, 9.98, y, LGREY, 19050, tail="triangle")
        for j, p in enumerate(port):
            pr, col = SYM[p]
            x0 = 10.10 + j * 0.95
            shape(s, f"out_{code}_{p}", x0, y - 0.30, 0.36, 0.36 if pr != "triangle" else 0.32, pr, fill=col)
            text(s, f"outl_{code}_{p}", x0 - 0.30, y + 0.08, 0.96, 0.28, [[(p, 13, col if p != "DTT" else AMBER_D,
                                                                            True)]], align="ctr")


# ------------------------------------------------------------------ 13 -> 14: the 1,320 ring and its demand axis
def s13():
    s = SL[12]
    pb, pa = sh(s, "panel_Balanced"), sh(s, "panel_Arterial")
    fb = shape(s, "plan_active_bal", pb.left / E - 0.04, pb.top / E - 0.04, pb.width / E + 0.08, pb.height / E + 0.08,
               "roundRect", fill=None, line=TEAL, lw=34925, adj=8000)
    fa = shape(s, "plan_active_art", pa.left / E - 0.04, pa.top / E - 0.04, pa.width / E + 0.08, pa.height / E + 0.08,
               "roundRect", fill=None, line=TEAL, lw=34925, adj=8000)
    gs = read_effects(s, like=LIKE)
    gs[0]["stages"][0] = [(fb, "fade_out", 0, 400), (fa, "fade", 100, 400)] + gs[0]["stages"][0]
    set_timing(s, gs)
    rename(sh(s, "int_pt1320"), "!!Demand1320")
    rename(sh(s, "int_q1320"), "!!Demand1320lab")
    rename(sh(s, "int_axis"), "!!DemandAxis")
    for nm, pt in (("int_head", 20), ("int_sub", 16), ("int_l0", 16), ("int_l1", 16), ("int_l2", 16), ("int_t0", 16),
                   ("int_t1", 16), ("int_t2", 16), ("int_x2", 16)):
        set_size(sh(s, nm), pt)


def s14():
    s = SL[13]
    X = lambda q: 4.84 + (q - 720) * 0.007
    ring, lab = sh(s, "pt1_1320"), sh(s, "ptl1_1320")
    set_timing(s, groups_without(s, {"pt1_1320", "ptl1_1320"}))       # rebuilt: one clean childTnLst per node
    rename(ring, "!!Demand1320")
    rename(lab, "!!Demand1320lab")
    line(s, "!!DemandAxis", X(720) - 0.40, 5.19, X(1680) + 0.40, 5.19, LGREY, 15875, before=sh(s, "pt1_720"))
    set_paras(sh(s, "obslab0"), ["observed: 720–1,200 veh/h"])
    o0 = sh(s, "obslab0")
    geom(o0, left=8.35, top=3.12, width=4.45, height=0.62)
    p = o0.text_frame.add_paragraph()
    r = p.add_run()
    r.text = "supported at both ends in 3 of 4 restriction settings"
    r.font.size, r.font.name = Emu(14 * 12700), "Calibri"
    r.font.color.rgb = RGBColor.from_string(GREY)
    o0.text_frame.paragraphs[0].runs[0].font.size = Emu(16 * 12700)
    ob = sh(s, "obslab1")
    set_paras(ob, ["observed: 1,320–1,680 veh/h"])
    ob.text_frame.paragraphs[0].runs[0].font.size = Emu(16 * 12700)
    geom(ob, height=0.62)
    p = ob.text_frame.add_paragraph()
    r = p.add_run()
    r.text = "no, upper or lower restriction"
    r.font.size, r.font.name = Emu(14 * 12700), "Calibri"
    r.font.color.rgb = RGBColor.from_string(GREY)
    for nm, txt in (("splitlab0", "R2 fitted threshold · 960 veh/h"), ("splitlab1", "R2 fitted threshold · 1,440 veh/h")):
        set_paras(sh(s, nm), [txt])
        geom(sh(s, nm), left=sh(s, nm).left / E - 0.40, width=3.80)
    set_paras(sh(s, "mk_lab"), ["R2: SP"])
    set_size(sh(s, "mk_lab"), 14)
    cav = sh(s, "caveat")
    runs = cav.text_frame.paragraphs[0].runs
    runs[0].text = "At 1,320 veh/h with arterial priority and a central restriction, DTT leads. "
    runs[1].text = "R2 still selects SP."
    for r_ in runs:
        r_.font.size = Emu(18 * 12700)
    # legend: fitted parameter vs experimental result
    line(s, "leg_fit", 0.62, 5.95, 0.62, 6.25, TEAL, 31750, cap="flat")
    text(s, "leg_fit_lab", 0.80, 5.92, 3.10, 0.34, [[("fitted threshold: R2 parameter", 14, TEAL, True)]])
    line(s, "leg_obs", 0.55, 6.35, 0.75, 6.35, GREY, 25400, cap="flat")
    text(s, "leg_obs_lab", 0.80, 6.20, 3.10, 0.34, [[("observed interval: experiment", 14, GREY, True)]])
    geom(sh(s, "caveat"), top=6.58)
    set_paras(sh(s, "footer_source"), ["R2 selects SP up to and including its threshold, DTT above; the same thresholds "
                                       "in all 24 folds. Hollow rings: validation levels (new seeds)."])
    set_morph(s, 800)


# ------------------------------------------------------------------ 16, 17: one idea per click
def s16():
    s = SL[15]
    gs = read_effects(s)
    first = gs[0]["stages"][0]
    r2 = [e for e in first if "R2" in e[0].name]
    r4 = [e for e in first if "R2" not in e[0].name]
    gs = [{"stages": [r2]}, {"stages": [r4]}] + gs[1:]
    set_timing(s, gs)


def s17():
    s = SL[16]
    gs = read_effects(s)
    g2 = gs[1]["stages"]
    rem = [[e for e in st if e[0].name.startswith("rem_")] for st in g2]
    keep = [[e for e in st if not e[0].name.startswith("rem_")] for st in g2]
    gs[1]["stages"] = [st for st in keep if st]
    gs.insert(2, {"stages": [[e for st in rem for e in st]]})
    set_size(sh(s, "rem_lab"), 15)
    geom(sh(s, "rem_lab"), width=0.82)
    set_timing(s, gs)


# ------------------------------------------------------------------ 19 -> 20: the held-out cartouche
def cartouche(s, name, x, y, w, h):
    return text(s, name, x, y, w, h, [[("Held out", 15, CORAL, True)], [("1,680 veh/h", 17, CORAL, True)]],
                align="ctr", anchor="ctr", fill=WHITE, line=CORAL, prst="roundRect", lw=25400, adj=30000, spc=88)


def s19_20():
    s, t = SL[18], SL[19]
    remove(sh(s, "test_lab"))
    gs = read_effects(s)
    c = cartouche(s, "!!HeldOut1680", 0.50, 5.98, 1.72, 0.72)
    gs[0]["stages"].append([(c, "zoom", 0, 400)])
    set_timing(s, gs)
    for nm in ("lv_q1680", "lv_role1680"):
        remove(sh(t, nm))
    text(t, "!!HeldOut1680", 9.70, 2.03, 2.10, 0.40, [[("Held out · 1,680 veh/h", 14, CORAL, True)]], align="ctr",
         anchor="ctr", fill=WHITE, line=CORAL, prst="roundRect", lw=25400, adj=50000)
    gt = read_effects(t)
    E_ = effects_of(gt)
    c1 = [(sh(t, "hl0"), "fade", 0, 400), (sh(t, "hv0"), "fade", 200, 400)] + \
         [E_[n] for n in ("hl1", "hb1", "hv1")]
    c2 = [E_[n] for n in ("hl2", "hb2", "hv2")] + [(E_["takeaway"][0], "fade", 700, 400)]
    set_timing(t, [{"stages": [c1]}, {"stages": [c2]}])
    set_morph(t, 900)


# ------------------------------------------------------------------ 22 -> 23: the two validation demands
def s22():
    s = SL[21]
    for x in list(s.shapes):
        if not (x.name.startswith("nav_") or x.name in ("title", "footer_source", "slide_number")):
            remove(x)
    t = sh(s, "title")
    runs = t.text_frame.paragraphs[0].runs
    runs[0].text = "Frozen R2 beats fixed DTT at both demands"
    set_size(t, 44 if FONT.getlength(runs[0].text) / 1000 * 44 / 72 <= 11.9 else 42)
    set_paras(sh(s, "footer_source"), ["E5: 1,080 and 1,320 veh/h × 4 restrictions × 2 signal plans × SP, DTT, TECO10 × "
                                       "seeds 8201–8203. Regret against the best of SP, DTT and TECO10 in each context."])
    text(s, "val_sub", 0.60, 1.55, 12.13, 0.40, [[("16 new contexts · 144 runs · new paired seeds · same network · ", 18,
                                                   INK), ("selectors frozen before the new runs", 18, TEAL, True)]])
    ROWS = ((1080, 3.00, "E006"), (1320, 4.30, "E014"))
    for q, yc, _ in ROWS:
        text(s, f"!!Demand{q}", 0.60, yc - 0.33, 2.20, 0.66, [[(f"{q:,}\xa0veh/h", 16, NAVY, True)]], align="l",
             anchor="ctr", fill=WHITE, line=NAVY, prst="roundRect", lw=19050, adj=50000, ins=0.36)
        shape(s, f"!!Ring{q}", 0.74, yc - 0.12, 0.24, 0.24, "ellipse", fill=WHITE, line=NAVY, lw=25400)
    # click 1: what transfers
    c1 = [(text(s, "l_head", 2.90, 2.08, 4.50, 0.40, [[("What transfers · mean regret", 18, NAVY, True)]]), "fade", 0, 300)]
    X0, K = 3.84, 46.0
    ax = line(s, "l_axis", X0, 2.55, X0, 4.80, LGREY, 19050)
    c1.append((ax, "fade", 0, 300))
    for k, (q, yc, _) in enumerate(ROWS):
        for j, (lab, key, col, dy) in enumerate((("R2", "R2", TEAL, -0.40), ("Fixed DTT", "fixed", AMBER, 0.04))):
            v = BYQ[str(q)][key]
            l_ = text(s, f"lb{k}{j}", 2.84, yc + dy, 0.92, 0.36, [[(lab, 14, NAVY, True)]], align="r", anchor="ctr")
            b = shape(s, f"bar{k}{j}", X0, yc + dy + 0.02, max(v * K, 0.04), 0.32, fill=col)
            vt = text(s, f"bv{k}{j}", X0 + v * K + 0.10, yc + dy - 0.02, 1.10, 0.40, [[(f"{v:.4f}", 20, INK, True)]],
                      anchor="ctr")
            d0 = k * 500 + j * 150
            c1 += [(l_, "fade", d0, 300), (b, "wipe_l", d0, 500), (vt, "fade", d0 + 300, 300)]
    sec = text(s, "all16", 0.60, 5.12, 6.70, 0.66,
               [[("All 16 contexts: ", 15, NAVY, True), (f"fixed DTT {REG['fixed']:.5f} · R2 {REG['R2']:.5f} · R4 full "
                                                         f"= 3-policy rule {REG['R4_full']:.5f}", 15, INK)],
                [("R4 full and the 3-policy rule take the same 16 decisions", 15, GREY)]])
    c1.append((sec, "fade", 1100, 400))
    # click 2: where the choice gets harder (close-up on the central restriction)
    dim = shape(s, "dim_left", 2.82, 2.02, 4.62, 2.98, fill=BG, alpha=48)
    panel = shape(s, "zoom_panel", 7.50, 2.02, 5.30, 4.00, "roundRect", fill=WHITE, line=CORAL, lw=19050, adj=5000)
    c2 = [(dim, "fade", 0, 400), (panel, "zoom", 0, 500),
          (text(s, "r_head", 7.70, 2.10, 5.00, 0.40, [[("Central restriction · arterial priority", 18, NAVY, True)]]),
           "fade", 300, 300)]
    XL, XR, VMIN, VMAX = 7.95, 12.45, -0.10, 0.15
    XG = lambda v: XL + (v - VMIN) / (VMAX - VMIN) * (XR - XL)
    for k, (q, yc, cid) in enumerate(ROWS):
        rl = line(s, f"row{k}", XL, yc, XR, yc, GRID, 12700)
        z = line(s, f"zero{k}", XG(0), yc - 0.26, XG(0), yc + 0.26, LGREY, 19050)
        dots = [shape(s, f"seed{k}{j}", XG(v) - 0.10, yc - 0.10, 0.20, 0.20, "ellipse", fill=CORAL, line=WHITE, lw=9525)
                for j, v in enumerate(sorted(SEEDS[cid]))]
        m = SPT[cid]["mean_dJ"]
        mk = line(s, f"mean{k}", XG(m), yc - 0.28, XG(m), yc + 0.28, NAVY, 31750)
        msg = ("mean −0.054 · SP better" if m < 0 else "mean +0.102 · TECO10 ahead of SP · DTT best")
        ml = text(s, f"msg{k}", XL - 0.15, yc + 0.30, XR - XL + 0.30, 0.34, [[(msg, 16, CORAL, True)]],
                  align="l" if m < 0 else "r")
        d0 = 400 + k * 450
        c2 += [(rl, "fade", d0, 300), (z, "fade", d0, 300)] + [(d, "zoom", d0 + 100 + j * 80, 300)
                                                               for j, d in enumerate(dots)] + \
              [(mk, "fade", d0 + 350, 300), (ml, "fade", d0 + 350, 300)]
    for v in (-0.1, 0.0, 0.1):
        c2.append((text(s, f"tick{v}", XG(v) - 0.45, 5.08, 0.90, 0.30,
                        [[(f"{v:+.1f}".replace("-", "−") if v else "0", 14, GREY)]], align="ctr"), "fade", 400, 300))
    c2.append((text(s, "signs", 7.60, 5.36, 5.10, 0.30, [[("← SP better   ", 14, SPC, True), ("J(SP) − J(TECO10)", 14,
                                                                                               GREY),
                                                         ("   TECO10 better →", 14, TECOC, True)]], align="ctr"),
               "fade", 400, 300))
    c2.append((text(s, "ties", 7.60, 5.66, 5.10, 0.30, [[("other arterial-priority contexts: 6 of 8 exact SP = TECO10 ties",
                                                          14, GREY, False, True)]], align="ctr"), "fade", 1300, 300))
    set_timing(s, [{"stages": [c1]}, {"stages": [c2]}])


def s23():
    s = SL[22]
    for nm, q in (("nt_mid1", 1080), ("nt_mid2", 1320)):
        x = sh(s, nm)
        set_paras(x, [f"{q:,} veh/h"])
        x.text_frame.paragraphs[0].runs[0].font.bold = True
        x.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor.from_string(NAVY)
        rename(x, f"!!Demand{q}")
    for q in (1080, 1320):
        rename(sh(s, f"pv{q}"), f"!!Ring{q}")
    set_paras(sh(s, "axlab"), ["scheduled demand (veh/h): five discrete levels simulated on the same synthetic network"])
    set_paras(sh(s, "ev_sub"), ["3 sampled levels × 8 contexts × 3 paired seeds; 2 validation levels with new seeds "
                                "(144 runs); frozen R2 beat fixed DTT at both"])
    set_morph(s, 900)


# ------------------------------------------------------------------ 24 -> 25: the O-D route reaches D
def s24():
    s = SL[23]
    O, D = (8.16, 3.55), (12.54, 3.55)
    pts = [(O[0] + 0.21, O[1]), (8.75, 3.55), (8.75, 4.75), (12.05, 4.75), (12.05, 3.55), (D[0], D[1])]
    route = poly(s, "final_route", pts, TEAL, 44450, before=sh(s, "net_j00"))
    v0 = (8.45, 3.55)
    veh = shape(s, "final_vehicle", v0[0] - 0.15, v0[1] - 0.09, 0.30, 0.18, "roundRect", fill=NAVY, line=WHITE,
                lw=12700, adj=35000)
    vp = [(0, 0), (8.75 - v0[0], 0), (8.75 - v0[0], 1.20), (12.05 - v0[0], 1.20), (12.05 - v0[0], 0),
          (12.30 - v0[0], 0)]
    set_timing(s, [{"stages": [[(route, "wipe_l", 0, 900)], [(veh, "fade", 0, 150), (veh, ("path", vp), 100, 1500)]]}])


s03(); s05_06(); s09(); s11(); s13(); s14(); s16(); s17(); s19_20(); s22(); s23(); s24()
for n, d in ((2, 900), (3, 900), (9, 800), (13, 900), (16, 800), (25, 700)):
    set_morph(SL[n - 1], d)
N.apply(SL, NM.SCRIPT, NM.TAIL)
prs.save(OUT)
print("saved", OUT)
