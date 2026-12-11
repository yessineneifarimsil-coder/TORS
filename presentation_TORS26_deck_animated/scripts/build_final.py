"""Build TORS26_Conference_Deck_Animated_Morph_Final.pptx from the chosen deck (copy).
Input : work/stage1.pptx = input/TORS26_Conference_Deck_Animated.pptx with one structural change: the leave-one-
        context-out protocol slide (duplicate of 'Harder test: hide a whole demand level') inserted after the
        'What is adapting worth?' divider, in section 'Value'.
Every changed number is asserted against the archived results (routing_corrections, routing_regime_study/analysis2,
tors26_extension_intermediate_demand)."""
import copy, csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from pptx import Presentation
from lib import *          # noqa: F401,F403
import lib
import notes_deck

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TORS = os.path.dirname(ROOT)
SRC = os.environ.get("TORS_SRC") or os.path.join(ROOT, "work", "stage1.pptx")
OUT = os.environ.get("TORS_OUT") or os.path.join(ROOT, "build", "TORS26_Conference_Deck_Animated_Morph_v2.pptx")

# ------------------------------------------------------------------ palette and type of the chosen deck
NV, GR, MU, PN, LN = "0F1B2D", "52627A", "8592A6", "F1F4F9", "E6EAF0"
SPc, DTc, TEc, RD, PK, TR, AMB, TT, RDL = ("F2A33A", "0E8FA3", "1F9D68", "D93F44", "EC5C93", "2B3B5C", "B36B00",
                                           "0B7A8C", "FDEDEE")
MU2 = "6B7A90"
FONT = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", 1000)
fits = lambda t, pt, w: FONT.getlength(t) / 1000 * pt / 72 <= w

# ------------------------------------------------------------------ facts, checked against the archives
J = {}
for r in csv.DictReader(open(os.path.join(TORS, "routing_corrections", "analysis", "development_runs.csv"))):
    j = 0.5 * float(r["time_s"]) / 542.8443345247481 + 0.5 * float(r["co2_g"]) / 1263.5148273965992
    J.setdefault((r["context"], r["setting"]), []).append(j)
mean = {k: sum(v) / len(v) for k, v in J.items()}
TIES = sorted(c for c in {k[0] for k in mean} if abs(mean[(c, "SP")] - mean[(c, "TECO10")]) < 1e-12
              and mean[(c, "SP")] <= min(mean[(c, "DTT")], mean[(c, "TECO10")]) + 1e-12)
assert TIES == ["D002", "D004", "D008", "D010", "D012", "D016"], TIES       # all arterial priority
X2 = json.load(open(os.path.join(TORS, "routing_regime_study", "analysis2", "extend.json")))["regime_decomposition"]
lvl = ("720", "1200", "1680")
fold_fixed = {}
for h in lvl:                                   # fixed policy chosen on the two training levels of each fold
    train = [q for q in lvl if q != h]
    pick = min(("SP", "DTT", "TECO10"), key=lambda p: sum(X2[q][p] for q in train))
    fold_fixed[h] = (pick, X2[h][pick])
assert [(p, round(v, 5)) for p, v in fold_fixed.values()] == [("DTT", 0.03422), ("DTT", 0.05633), ("TECO10", 0.5802)]
TREE = {"720": 0.02456, "1200": 0.05633, "1680": 0.14856}                  # manuscript §6.7
HIND = {h: X2[h]["DTT"] for h in lvl}
assert [round(HIND[h], 5) for h in lvl] == [0.03422, 0.05633, 0.0]
MEAN = (sum(HIND.values()) / 3, 0.07649, sum(v for _, v in fold_fixed.values()) / 3)   # tree: manuscript pooled value
assert abs(sum(TREE.values()) / 3 - MEAN[1]) < 2e-5
assert [round(x, 5) for x in MEAN] == [0.03018, 0.07649, 0.22359], MEAN
S5 = json.load(open(os.path.join(TORS, "tors26_extension_intermediate_demand", "results", "summary.json")))
assert round(S5["all_16"]["R2"]["mean_regret"], 5) == 0.01298

prs = Presentation(SRC)
SL = list(prs.slides)
assert len(SL) == 30
T = lambda n: sh(SL[n - 1], "Text 0")
titles = [T(n).text_frame.text for n in range(1, 25)]
assert titles[12] == "Harder test: hide a whole demand level" and titles[13].startswith("Picking the right")


def retitle(n, txt):
    t = T(n)
    r = t.text_frame.paragraphs[0].runs
    r[0].text = txt
    for x in r[1:]:
        x._r.getparent().remove(x._r)
    pt = r[0].font.size.pt if r[0].font.size else 30
    assert fits(txt, pt, 12.0), (n, txt)


def para_text(shape, i, txt):
    p = shape.text_frame.paragraphs[i]
    p.runs[0].text = txt
    for x in p.runs[1:]:
        x._r.getparent().remove(x._r)


def tag(slide, txt):
    """Protocol tag, top right, in the deck's chip style."""
    return text(slide, "protocol_tag", 9.73, 0.22, 3.00, 0.36, [[(txt, 11, TT, True)]], align="ctr", anchor="ctr",
                fill=PN, line=LN, prst="roundRect", lw=6350, adj=50000)


# ================================================================== 02 -> 03: the network shrinks onto the case
s2, s3 = SL[1], SL[2]
net2 = [x for x in s2.shapes if re.fullmatch(r"net_\d+", x.name)]
assert len(net2) == 40
K, OX, OY, X0, Y0 = 0.40, 9.98, 0.42, 0.62, 2.25
LOWER = {"net_12", "net_20", "net_21", "net_22", "net_13"}
CORR = {f"net_{k}" for k in range(8, 23)} - LOWER
for x in net2:
    el = copy.deepcopy(x._element)
    sid = next_id(s3)
    cnv = el.xpath("./p:nvSpPr/p:cNvPr")[0]
    cnv.set("id", str(sid))
    cnv.set("name", "!!" + x.name)
    off, ext = el.xpath("./p:spPr/a:xfrm/a:off")[0], el.xpath("./p:spPr/a:xfrm/a:ext")[0]
    L, Tp, W, H = x.left / E, x.top / E, x.width / E, x.height / E
    if x.name in ("net_38", "net_39"):          # O and D keep a readable size
        cx, cy = OX + (L + W / 2 - X0) * K, OY + (Tp + H / 2 - Y0) * K
        off.set("x", str(round((cx - 0.13) * E))); off.set("y", str(round((cy - 0.13) * E)))
        ext.set("cx", str(round(0.26 * E))); ext.set("cy", str(round(0.26 * E)))
        for rpr in el.iter(A + "rPr"):
            rpr.set("sz", "800")
    elif W > 0.15 and abs(W - H) < 0.01:          # junctions
        cx, cy = OX + (L + W / 2 - X0) * K, OY + (Tp + H / 2 - Y0) * K
        off.set("x", str(round((cx - 0.045) * E))); off.set("y", str(round((cy - 0.045) * E)))
        ext.set("cx", str(round(0.09 * E))); ext.set("cy", str(round(0.09 * E)))
    else:
        off.set("x", str(round((OX + (L - X0) * K) * E))); off.set("y", str(round((OY + (Tp - Y0) * K) * E)))
        ext.set("cx", str(round(W * K * E))); ext.set("cy", str(round(H * K * E)))
    for ln in el.iter(A + "ln"):
        w = int(ln.get("w", "12700"))
        col = ln.find(A + "solidFill/" + A + "srgbClr")
        if x.name in LOWER:
            ln.set("w", "34925"); col is not None and col.set("val", NV)
        elif x.name in CORR:
            ln.set("w", "15875"); col is not None and col.set("val", "C3CBD8")
        elif x.name in ("net_23", "net_24"):
            ln.set("w", "19050"); col is not None and col.set("val", "D5DBE5")
        elif x.name == "net_25":
            ln.set("w", "50800")
        else:
            ln.set("w", str(max(6350, int(w * 0.5))))
    s3.shapes._spTree.append(el)
    rename(x, "!!" + x.name)
text(s3, "case_lab", 9.98, 1.73, 2.74, 0.24, [[("1,200 veh/h · lower corridor restricted", 10, GR, True)]],
     align="ctr")
# arterial-priority case: SP is tied exactly with TECO10 (D016)
assert "D016" in TIES
tie3 = text(s3, "b_tie", 7.21, 5.30, 5.20, 0.26, [[("TECO10 ties SP exactly here: same routes, same cost", 12, TEc,
                                                    True)]])
clone_anim(s3, sh(s3, "b_margin"), tie3)
set_paras(sh(s3, "source"), ["Source: manuscript Table 3 (margins +0.4196 ± 0.0334 and −0.0954 ± 0.0129 SE), Fig. 3b; "
                             "SP = TECO10 in context D016 (archived runs). Cost units: slide 7."])
set_morph(s3, 1000)

# ================================================================== 03 -> 04: the SP and DTT pills join the portfolio
s4 = SL[3]
rename(sh(s3, "a_win"), "!!PillDTT")
rename(sh(s3, "b_win"), "!!PillSP")
rename(sh(s4, "B_p1"), "!!PillDTT")
rename(sh(s4, "B_p0"), "!!PillSP")
drop_targets(s4, [sh(s4, n) for n in ("B_bg", "B_h", "!!PillSP", "!!PillDTT", "B_p2")])
fix_first_nodes(s4)
set_morph(s4, 900)

# ================================================================== 09: exact ties vs uncertain margins; 1,200 band
s9 = SL[8]
COLS = ["None|Balanced", "None|Arterial", "U|Balanced", "U|Arterial", "C|Balanced", "C|Arterial", "L|Balanced",
        "L|Arterial"]
tie_cells = {"c0_1", "c0_3", "c0_7", "c1_1", "c1_3", "c1_7"}                # D002 D004 D008 D010 D012 D016
assert sorted(f"D{(int(n[1]) * 8 + int(n[3]) + 1):03d}" for n in tie_cells) == TIES


def mark_ties(s, animate=True):
    for nm in sorted(tie_cells):
        c = sh(s, nm)
        st = shape(s, nm + "_tie", c.left / E + 0.08, c.top / E + c.height / E - 0.17, c.width / E - 0.16, 0.10,
                   "roundRect", fill=TEc, adj=50000)
        p = c.text_frame.add_paragraph()
        r = p.add_run()
        r.text = "= TECO10"
        r.font.size, r.font.bold, r.font.name = Emu(10 * 12700), True, "Calibri"
        r.font.color.rgb = RGBColor.from_string(NV)
        p.alignment = c.text_frame.paragraphs[0].alignment
        if animate:
            clone_anim(s, c, st)


mark_ties(s9)
sh(s9, "sm0").text_frame.paragraphs[0].runs[1].text = " 8 of 8 (3 ties)"
sm1 = sh(s9, "sm1")
for p_, (t_, col) in zip(sm1.text_frame.paragraphs, (("TECO10 3", "167A50"), ("DTT 2", TT), ("SP = TECO10 3", AMB))):
    p_.runs[0].text = t_
    p_.runs[0].font.color.rgb = RGBColor.from_string(col)
lg = shape(s9, "lg_tie", 7.45, 5.80, 0.45, 0.10, "roundRect", fill=TEc, adj=50000)
lgt = text(s9, "lg_tie_t", 8.02, 5.74, 4.70, 0.30, [[("exact tie SP = TECO10 (6 contexts, all arterial)", 12, GR)]])
cells = [sh(s9, f"c1_{k}") for k in range(8)]
bands = []
for nm in ("!!Band1200a", "!!Band1200b"):
    b = shape(s9, nm, 2.08, 3.76, 8.86, 0.92, "roundRect", fill="DDF1F4", adj=12000, before=cells[0])
    clone_anim(s9, cells[0], b)
    bands.append(b)
set_paras(sh(s9, "source"), ["Source: manuscript Fig. 3b, §6.2, Table 3. Dashed: balanced central at 720 veh/h (−0.0195 ± "
                             "0.0220) and arterial central at 1,200 veh/h (+0.0488 ± 0.0423). Ties: archived runs."])

# ================================================================== 09 -> 10: the 1,200 band lands on both demand axes
s10 = SL[9]
for nm, g, first in (("!!Band1200a", "balF_g1", "balB0"), ("!!Band1200b", "artF_g1", "artB0")):
    x = sh(s10, g).left / E
    shape(s10, nm, x - 0.16, 2.55, 0.32, 2.17, "roundRect", fill="DDF1F4", adj=30000, before=sh(s10, first))
para_text(sh(s10, "mm"), 1, "Under arterial priority, the observed switch moves to the next demand interval in three of "
                            "four restriction settings. Dashed: one end of the interval within 2 standard errors.")
set_morph(s10, 900)

# ================================================================== 13 (new): leave-one-context-out, 23 fit + 1 test
s13 = SL[12]
sh(s13, "chip").text_frame.paragraphs[0].runs[0].text = "02 · WHAT ADAPTING IS WORTH"
retitle(13, "Each context is chosen for without being seen")
set_paras(sh(s13, "kicker"), ["Leave-one-context-out: fit on 23 contexts, choose for the 24th, repeat for all 24 "
                              "(the 3 seeds of a context always move together)"])
for r_ in range(3):
    for c_ in range(8):
        nm = f"c{r_}_{c_}" if r_ < 2 else f"q{c_}"
        c = sh(s13, nm)
        rename(c, f"cell{r_}_{c_}")
        set_paras(c, [f"D{r_ * 8 + c_ + 1:03d}"])
        c.text_frame.paragraphs[0].runs[0].font.size = Emu(11 * 12700)
        c.text_frame.paragraphs[0].runs[0].font.bold = False
        c.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor.from_string(MU)
        c.fill.solid(); c.fill.fore_color.rgb = RGBColor.from_string(PN)
        ln = c._element.find(P + "spPr/" + A + "ln")
        for d in ln.findall(A + "prstDash"):
            ln.remove(d)
        c.line.color.rgb = RGBColor.from_string(LN); c.line.width = Emu(6350)
for nm in ("hr2",):
    for r_ in sh(s13, nm).text_frame.paragraphs[0].runs:
        r_.font.color.rgb = RGBColor.from_string(NV)
d9 = sh(s13, "cell1_0")
test = text(s13, "test_cell", d9.left / E - 0.05, d9.top / E - 0.05, d9.width / E + 0.10, d9.height / E + 0.10,
            [[("?", 20, RD, True)], [("D009", 10, RD, True)]], align="ctr", anchor="ctr", fill=RDL, line=RD,
            prst="roundRect", lw=28575, dash="dash", adj=12000, spc=85)
fl, cl = sh(s13, "fitlab"), sh(s13, "chlab")
para_text(fl, 1, "23 contexts")
geom(fl, top=2.95)
para_text(cl, 0, "test"); para_text(cl, 1, "1 context, not seen in fitting")
geom(cl, top=3.90)
set_paras(sh(s13, "rep"), ["Repeated 24 times: each context is the test once. Its demand level, restriction and plan "
                           "still appear in training."])
set_paras(sh(s13, "source"), ["Source: manuscript §4.4, §4.6, Table 6 (leave-one-context-out, 24 folds)."])
tag(s13, "Protocol 1 · one context out")
set_timing(s13, [{"stages": [[(test, "zoom", 0, 450), (cl, "fade", 250, 400), (fl, "fade", 450, 400)],
                             [(sh(s13, "rep"), "ascend", 0, 500)]]}])
s13.notes_slide  # create the notes part

# ================================================================== 14 -> 15: zoom on fixed DTT, tree and hindsight
s14, s15 = SL[13], SL[14]
pairs = {"axis": "axis", "rb2_b": "zb0_b", "rb3_b": "zb1_b", "rb4_b": "zb2_b", "rb2_l": "zb0_l", "rb3_l": "zb1_l",
         "rb4_l": "zb2_l", "rb2_v": "zb0_v", "rb3_v": "zb1_v", "rb4_v": "zb2_v"}
alias = {"axis": "!!axis", "rb2_b": "!!barDTT", "rb3_b": "!!barTree", "rb4_b": "!!barHind", "rb2_l": "!!labDTT",
         "rb3_l": "!!labTree", "rb4_l": "!!labHind", "rb2_v": "!!valDTT", "rb3_v": "!!valTree", "rb4_v": "!!valHind"}
for a_, b_ in pairs.items():
    rename(sh(s14, a_), alias[a_])
    rename(sh(s15, b_), alias[a_])
zf = shape(s14, "!!ZoomFrame", 0.50, 3.50, 4.35, 2.28, "roundRect", fill=None, line=TT, lw=19050, dash="dash", adj=8000)
zl = text(s14, "zoom_lab", 3.75, 5.80, 1.10, 0.28, [[("zoom ×10", 11, TT, True)]], align="r")
for x in (zf, zl):
    clone_anim(s14, sh(s14, "!!valHind"), x)
shape(s15, "!!ZoomFrame", 0.45, 2.05, 7.95, 2.30, "roundRect", fill=None, line="5FD4E6", lw=19050, dash="dash", adj=6000)
text(s15, "zoom_lab", 6.20, 1.76, 2.20, 0.28, [[("axis ×10", 11, "5FD4E6", True)]], align="r")
set_morph(s15, 900)

# ================================================================== 16: per vehicle, the two gains shown separately
s16 = SL[15]
retitle(16, "Per vehicle: 13.00 s and 30.71 g of CO₂ less than fixed DTT")
sh(s16, "A_big").text_frame.paragraphs[0].runs[0].text = "−13.00 s"
sh(s16, "B_big").text_frame.paragraphs[0].runs[0].text = "−30.71 g"
set_paras(sh(s16, "A_cap"), ["hindsight choice (lowest combined cost): 409.25 s, 15.92 s below fixed DTT"])
set_paras(sh(s16, "B_cap"), ["hindsight choice (lowest combined cost): 1,106.12 g, 39.24 g below fixed DTT"])
set_paras(sh(s16, "modest"), ["Real but modest: fixed DTT is already a strong choice. Two separate physical gains; the "
                              "79.9 % is a share of decision regret. Hindsight minimises the combined cost, not time or "
                              "CO₂ alone."])
set_paras(sh(s16, "source"), ["Source: manuscript §6.4 (412.17 s and 1,114.64 g vs 425.17 s and 1,145.36 g; hindsight "
                              "409.25 s and 1,106.12 g)."])

# ================================================================== 17: one demand threshold per signal plan
s17 = SL[16]
retitle(17, "One demand threshold per signal plan matches the tree")
set_paras(sh(s17, "kicker"), ["Rule R2: one demand threshold per signal plan. SP up to and including the threshold, "
                              "DTT above."])
set_paras(sh(s17, "ld1_l"), ["One threshold, both plans"])
set_paras(sh(s17, "ld3_l"), ["One per signal plan (R2)"])
same = sh(s17, "same")
para_text(same, 0, "R2 and the depth-3 tree: same mean regret (0.00606), same maximum (0.11545), lowest cost in the same "
                   "21 of 24 contexts.")

# ================================================================== 18: divider
set_paras(sh(SL[17], "divsub"), ["So far one context was held out at a time: its demand level, restriction and plan all "
                                 "appeared in training. Now, two harder tests."])

# ================================================================== 19 -> 20: the held-out 1,680 row becomes the test result
s19, s20 = SL[18], SL[19]
set_paras(sh(s19, "kicker"), ["Leave-one-demand-out: fit on two levels (16 contexts), choose for the third (8 contexts "
                              "the selector has never seen)"])
set_paras(sh(s19, "rep"), ["Repeated for each level: 3 folds. Two fixed references: DTT, best on all 24 contexts "
                           "(hindsight), and the fixed policy chosen on each fold's training levels."])
tag(s19, "Protocol 2 · one demand level out")
mark_ties(s19, animate=False)
q0 = sh(s19, "q0")
hb = shape(s19, "!!HeldOut1680", 2.08, 4.68, 8.86, 0.92, "roundRect", fill=RDL, line=RD, lw=12700, adj=12000, before=q0)
clone_anim(s19, q0, hb)

for x in list(s20.shapes):
    if x.name not in ("chip", "Text 0", "kicker", "source") and "Slide Number" not in x.name:
        remove(x)
retitle(20, "The tree beats the training-chosen policy, not hindsight DTT")
set_paras(sh(s20, "kicker"), ["Leave one demand level out (3 folds). Mean regret in cost units; lower is better. Two "
                              "fixed references."])
set_paras(sh(s20, "source"), ["Source: manuscript §6.7, Fig. 4c (tree, fixed DTT). Training-chosen fixed policy: "
                              "recomputed per fold from the archived per-level regrets (DTT, DTT, TECO10)."])
tag(s20, "Protocol 2 · one demand level out")
AX, KK, BH, GAP, CAP = 2.75, 21.0, 0.24, 0.04, 4.75
ROWS = [("720 held out", "720", 2.02), ("1,200 held out", "1200", 3.02), ("1,680 held out", "1680", 4.02),
        ("Mean, 3 folds", "mean", 5.17)]
shape(s20, "!!HeldOut1680", 0.50, 3.94, 8.10, 0.96, "roundRect", fill=RDL, line=RD, lw=12700, adj=12000)
meanbox = shape(s20, "mean_frame", 0.50, 5.09, 8.10, 0.96, "roundRect", fill=None, line=NV, lw=19050, adj=12000)
line(s20, "axis", AX, 1.95, AX, 6.08, MU, 12700)
grp = {}
for lab, key, y in ROWS:
    bold = key in ("1680", "mean")
    l_ = text(s20, f"rl_{key}", 0.62, y + 0.20, 2.05, 0.40, [[(lab, 15, NV, bold)]], anchor="ctr")
    vals = ([HIND[key], TREE[key], fold_fixed[key][1]] if key != "mean" else list(MEAN))
    pol = (fold_fixed[key][0] if key != "mean" else "")
    effs = []
    for j, (v, col, nm) in enumerate(zip(vals, (DTc, TR, MU2), ("hind", "tree", "train"))):
        yy = y + j * (BH + GAP)
        L_ = min(max(v * KK, 0.03), CAP)
        b = shape(s20, f"b_{key}_{nm}", AX, yy, L_, BH, fill=col)
        lab_v = (f"{v:.5f}" if v > 0 else "0") + (f" · {pol}" if (nm == "train" and pol) else "")
        broken = v * KK > CAP
        if broken:      # axis break on the one bar that does not fit
            for dx in (0.55, 0.70):
                shape(s20, f"brk_{key}_{dx}", AX + CAP - dx, yy, 0.07, BH, "parallelogram", fill="FFFFFF",
                      adjs={"adj": 45000})
            vt = text(s20, f"v_{key}_{nm}", AX + CAP - 3.55, yy - 0.02, 2.75, BH + 0.04,
                      [[(lab_v + "  (axis broken)", 11, "FFFFFF", True)]], align="r", anchor="ctr")
        else:
            vt = text(s20, f"v_{key}_{nm}", AX + L_ + 0.08, yy - 0.02, 2.0, BH + 0.04,
                      [[(lab_v, 12, NV, bold)]], anchor="ctr")
        effs += [(b, "wipe_l", j * 120, 450), (vt, "fade", 300 + j * 120, 300)]
        if broken:
            effs += [(x, "fade", 300, 200) for x in s20.shapes if x.name.startswith(f"brk_{key}_")]
    grp[key] = effs
for j, (col, t_) in enumerate(((DTc, "fixed DTT, best on all 24 contexts (hindsight)"), (TR, "tree R4"),
                               (MU2, "fixed policy chosen on the fold's training levels"))):
    x0 = (0.62, 5.15, 6.85)[j]
    shape(s20, f"lg{j}", x0, 6.33, 0.25, 0.20, fill=col)
    text(s20, f"lgt{j}", x0 + 0.32, 6.28, (4.40, 1.60, 5.80)[j], 0.30, [[(t_, 12, GR)]])
why = text(s20, "why", 8.85, 1.98, 3.88, 2.40,
           [[("1,680 held out", 16, NV, True)],
            [("DTT is best in all 8 contexts. The tree, never trained this high, picks TECO10 in 4 of 8: "
              f"{TREE['1680']:.3f}. The training levels favour TECO10 as a fixed policy: {fold_fixed['1680'][1]:.3f}.",
              13.5, GR)]], fill=PN, prst="roundRect", adj=6000, ins=0.22, tins=0.18, spc=100)
msg = text(s20, "verdict", 8.85, 4.55, 3.88, 1.50,
           [[(f"Tree {MEAN[1]:.3f} < training-chosen {MEAN[2]:.3f}", 17, "FFFFFF", True)],
            [(f"Hindsight DTT is best on average ({MEAN[0]:.3f}), but it was named with the held-out level in view.",
              13, "FFFFFF")]], fill=NV, prst="roundRect", adj=8000, ins=0.22, tins=0.16, spc=100)
set_timing(s20, [{"auto": True, "stages": [grp["720"] + [(e[0], e[1], e[2] + 500, e[3]) for e in grp["1200"]]]},
                 {"stages": [grp["1680"] + [(why, "ascend", 700, 500)]]},
                 {"stages": [grp["mean"] + [(meanbox, "fade", 0, 300), (msg, "ascend", 700, 500)]]}])
set_morph(s20, 1000)

# ================================================================== 21 -> 22: the two validation demands reach the axis
s21, s22 = SL[20], SL[21]
set_paras(sh(s21, "kicker"), ["Independent campaign on the same simulated network at intermediate demand, scored with "
                              "selectors frozen beforehand"])
tag(s21, "Protocol 3 · frozen, 144 new runs")
set_paras(sh(s21, "nr1_l"), ["One per signal plan (R2)"])
for nm, x0 in (("!!Demand1080", 10.73), ("!!Demand1320", 11.78)):
    text(s21, nm, x0, 1.98, 0.95, 0.32, [[(nm[-4] + "," + nm[-3:] + " veh/h", 11, NV, True)]], align="ctr",
         anchor="ctr", fill="FFFFFF", line=NV, prst="roundRect", lw=12700, adj=50000)
set_paras(sh(s22, "kicker"), ["Arterial priority: interval where SP − DTT changes sign, after adding 1,080 and 1,320 "
                              "veh/h"])
tag(s22, "Protocol 3 · frozen, 144 new runs")
for nm, g in (("!!Demand1080", "gt1"), ("!!Demand1320", "gt3")):
    gx = sh(s22, g)
    cx = gx.left / E + gx.width / E / 2
    remove(gx)
    text(s22, nm, cx - 0.33, 4.78, 0.66, 0.30, [[(nm[-4] + "," + nm[-3:], 11, NV, True)]], align="ctr", anchor="ctr",
         fill="FFFFFF", line=NV, prst="roundRect", lw=12700, adj=50000)
thr = sh(s22, "thr")
lnx = thr._element.find(P + "spPr/" + A + "ln")
if lnx.find(A + "prstDash") is None:
    fill_el = [c for c in lnx if c.tag in (A + "solidFill", A + "noFill", A + "gradFill", A + "pattFill")]
    dash_el = parse_xml(f'<a:prstDash xmlns:a="{NS["a"]}" val="dash"/>')
    (fill_el[0].addnext(dash_el) if fill_el else lnx.insert(0, dash_el))
set_paras(sh(s22, "thr_t"), ["R2 fitted threshold 1,440"])
geom(sh(s22, "thr_t"), left=5.40, width=2.80)
text(s22, "leg_obs", 8.85, 4.62, 3.88, 0.30, [[("bars: observed intervals (experiment)", 12, GR)]])
text(s22, "leg_fit", 8.85, 4.92, 3.88, 0.30, [[("dashed line: fitted R2 threshold (a parameter)", 12, AMB)]])
set_morph(s22, 900)

# ================================================================== 23: takeaways
s23 = SL[22]
tk1, tk2 = sh(s23, "tk1"), sh(s23, "tk2")
para_text(tk1, 1, "Add one demand threshold per signal plan")
para_text(tk1, 3, "960 veh/h (balanced) and 1,440 veh/h (arterial priority) here, refitted on each network: four fifths "
                  "of the headroom inside the tested grid.")
para_text(tk2, 3, "Outside it, falling back to a fixed policy is a strategy still to test: beyond the fitted range the "
                  "tree trailed hindsight DTT.")

# ================================================================== 24 <-> 25-30: backups reachable from Thank you
s24 = SL[23]
BK = [("A1", "cost"), ("A2", "intervals"), ("A3", "leakage"), ("A4", "rules"), ("A5", "scope"), ("A6", "eco-routing")]
text(s24, "bk_head", 7.55, 5.95, 5.30, 0.28, [[("Backup for questions", 11, "AFC3D6", True)]])
for k, (a_, lab) in enumerate(BK):
    b = text(s24, f"bk_{a_}", 7.55 + k * 0.86, 6.27, 0.80, 0.44, [[(a_, 12, "FFFFFF", True)], [(lab, 8, "C9D6E3")]],
             align="ctr", anchor="ctr", fill="1B2A44", line="3A4B6A", prst="roundRect", lw=9525, adj=20000, spc=85)
    b.click_action.target_slide = SL[24 + k]
for k in range(6):
    s = SL[24 + k]
    assert sh(s, "chip").text_frame.text == f"BACKUP {BK[k][0]}"
    bb = text(s, "back_link", 10.93, 0.22, 1.80, 0.36, [[("← Thank you", 11, TT, True)]], align="ctr", anchor="ctr",
              fill=PN, line=LN, prst="roundRect", lw=6350, adj=50000)
    bb.click_action.target_slide = s24

# A3: the demand-level protocol now names both fixed references
tb = [x for x in SL[26].shapes if x.has_table][0].table
row = [r for r in tb.rows if r.cells[0].text_frame.text.startswith("Leave one demand level out")][0]
cell = row.cells[3].text_frame.paragraphs[0]
cell.runs[0].text = ("pooled 0.07649 vs fixed DTT 0.03018 (hindsight) and 0.22359 (training-chosen)")
for x in cell.runs[1:]:
    x._r.getparent().remove(x._r)

# ================================================================== v2.1: official spelling of the first author
OLD_NAME, NAME = "Mohamed Yessine Naifar", "Mohamed Yassine Neifar"
for s in (SL[0], SL[23]):
    for x in s.shapes:
        if x.has_text_frame:
            for p in x.text_frame.paragraphs:
                for r in p.runs:
                    r.text = r.text.replace(OLD_NAME, NAME)
assert NAME in sh(SL[0], "authors").text_frame.text and NAME in sh(SL[23], "who").text_frame.text
prs.core_properties.author = f"{NAME}, Ahmed Frikha, Nadir Farhi"
prs.core_properties.last_modified_by = NAME

# ================================================================== v2.2: one motion language for openings
# The cover and each chapter divider collapse into the header of the next slide: number -> chip, question -> title,
# subtitle -> kicker. Every header carries the same !! names, so all Morph pairs keep it fixed.
HDR = {"chip": "!!Chip", "Text 0": "!!Title", "kicker": "!!Kicker"}
COVER = {"conf": "!!Chip", "Text 0": "!!Title", "subtitle": "!!Kicker"}
DIVIDER = {"divnum": "!!Chip", "Text 0": "!!Title", "divsub": "!!Kicker"}
for n in range(1, 31):
    mp = COVER if n == 1 else DIVIDER if n in (8, 12, 18) else {} if n == 24 else HDR
    for x in SL[n - 1].shapes:
        if x.name in mp:
            x.name = mp[x.name]
for n in (2, 9, 13, 19):
    hdr = {x.name for x in SL[n - 1].shapes}
    assert {"!!Chip", "!!Title", "!!Kicker"} <= hdr, n
    set_morph(SL[n - 1], 1200 if n == 2 else 1000)
for n in (13, 19, 20, 21, 22):                    # the protocol tag holds its place through the Morph pairs
    sh(SL[n - 1], "protocol_tag").name = "!!Protocol"

# ================================================================== v2.3: backups zoom out of the Thank-you buttons
# Each A button on slide 24 and a full-page card at the back of its backup share one !! name: the Morph on the backup
# grows the button into the page; the Morph on slide 24 shrinks it back when '← Thank you' is clicked. The backups are
# hidden slides: advancing past Thank you ends the show, and only the buttons (or slide number + Enter) open them.
tm = s24._element.find(P + "timing")
if tm is not None:                                 # static Thank-you slide: nothing replays on each return
    s24._element.remove(tm)
for k, (a_, _) in enumerate(BK):
    sh(s24, f"bk_{a_}").name = f"!!Zoom{a_}"
    s = SL[24 + k]
    card = shape(s, f"!!Zoom{a_}", 0, 0, 13.333, 7.5, prst="roundRect", fill="FFFFFF", adj=1200)
    tree = card._element.getparent()
    tree.remove(card._element)
    tree.insert(2, card._element)                  # behind everything (after nvGrpSpPr, grpSpPr)
    set_morph(s, 900)
    s._element.set("show", "0")
set_morph(s24, 900)
pres = prs.part._element
old = pres.find(P + "custShowLst")                 # hidden backups replace the two custom shows
if old is not None:
    pres.remove(old)

# ================================================================== v2.4: alternative text
# The photos carried local Windows temp paths as alt text; screen readers read them aloud.
ALT = {(1, "hero"): "Aerial photograph of a city street grid at night (decorative)",
       (5, "agimg"): "Operator in front of traffic-control screens (decorative)",
       (8, "divimg"): "Abstract light grid (decorative)", (12, "divimg"): "Abstract light grid (decorative)",
       (18, "divimg"): "Abstract network of lights (decorative)",
       (11, "qimg"): "Queue of cars in heavy traffic at night (decorative)",
       (24, "closeimg"): "Aerial photograph of a city at dusk (decorative)"}
for i, s in enumerate(SL, 1):
    for x in s.shapes:
        if x.shape_type == 13:
            cnv = x._element.nvPicPr.cNvPr
            if x.name == "overlay":
                cnv.set("descr", "")
                ext = parse_xml('<a:extLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:ext '
                                'uri="{C183D7F6-B498-43B3-948B-1728B52AA6E4}"><adec:decorative xmlns:adec="http://'
                                'schemas.microsoft.com/office/drawing/2017/decorative" val="1"/></a:ext></a:extLst>')
                if cnv.find(A + "extLst") is None:
                    cnv.append(ext)
            else:
                cnv.set("descr", ALT[(i, x.name)])
            assert "\\" not in cnv.get("descr", "")
prs.core_properties.title = "Context-Dependent Selection of Urban Routing Policies (IC TORS'26)"

# ================================================================== notes
notes_deck.apply(SL)
prs.save(OUT)


def fix_content_types(path):
    """python-pptx turns the deck's non-standard Default 'image/jpg' into per-part Overrides; restore one Default."""
    import shutil, zipfile
    tmp = path + ".tmp"
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "[Content_Types].xml":
                ct = data.decode()
                ct = re.sub(r'<Override PartName="/ppt/media/[^"]+\.jpg" ContentType="image/jpe?g"/>', "", ct)
                if 'Extension="jpg"' not in ct:
                    ct = ct.replace("<Default ", '<Default Extension="jpg" ContentType="image/jpeg"/><Default ', 1)
                data = ct.encode()
            zout.writestr(item, data)
    shutil.move(tmp, path)


fix_content_types(OUT)
print("saved", OUT)
