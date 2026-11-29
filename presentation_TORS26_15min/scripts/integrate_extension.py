"""Integrate the E5 intermediate-demand validation (144 runs) into the user's 15-minute deck.

Input : build/stage1.pptx  = input/TORS26_Conference_15min_Revisee.pptx with one structural change made beforehand
        (old slide 22 duplicated by the pptx skill's add_slide.py and inserted after slide 21; the copy was added to
        the 'Unseen demand' section and to the 'Full talk 15:00' custom show).
Output: build/TORS26_Conference_15min_Revisee_v2.pptx
Every number comes from tors26_extension_intermediate_demand/results/ (summary.json, paired_sp_teco10.csv,
sp_dtt_margins_intermediate.json) and is asserted against those files below.
Existing shapes are edited by name, in place, so the deck's own animations keep their targets; the few shapes added
to animated slides are attached to the same click as their neighbours."""
import copy, csv, json, os, re
from lxml import etree
from pptx import Presentation
from pptx.util import Emu
from pptx.oxml import parse_xml
from pptx.dml.color import RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(os.path.dirname(ROOT), "tors26_extension_intermediate_demand", "results")
SRC = os.path.join(ROOT, "build", "stage1.pptx")
OUT = os.path.join(ROOT, "build", "TORS26_Conference_15min_Revisee_v2.pptx")
E = 914400
NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
P, A = "{%s}" % NS["p"], "{%s}" % NS["a"]
NAVY, INK, GREY, LGREY, GRID = "12283A", "1D2B36", "5B6B75", "8A99A3", "D6D9D4"
TEAL, TEAL_L, AMBER, AMBER_D, AMBER_L = "1B7F79", "D6ECE9", "B87A12", "7E520A", "F6E9CE"
CORAL, PANEL, SPC, TECOC, BG = "C2503A", "EDEEE9", "6D4C9F", "4F8A2B", "F7F6F1"

# ---------------------------------------------------------------- numbers, checked against the result files
S = json.load(open(os.path.join(EXT, "summary.json")))
REG = {k: S["all_16"][k]["mean_regret"] for k in ("fixed", "R2", "R4_full", "simple_rule3")}
LOW = {k: S["all_16"][k]["lowest_cost"] for k in ("fixed", "R2", "R4_full")}
assert (round(REG["fixed"], 5), round(REG["R2"], 5), round(REG["R4_full"], 5)) == (0.04977, 0.01298, 0.00995)
assert REG["simple_rule3"] == REG["R4_full"] and S["all_16"]["agreement_simple_vs_R4_full"] == 16
assert (LOW["fixed"], LOW["R2"], LOW["R4_full"]) == (8, 14, 13)
assert round(S["balanced_8"]["fixed"]["mean_regret"], 4) == 0.0031 and round(S["arterial_8"]["fixed"]["mean_regret"], 4) == 0.0964
SPT = S["sp_minus_teco10_by_context"]
assert sum(1 for v in SPT.values() if v["mean_dJ"] == 0) == 6
assert round(SPT["E006"]["mean_dJ"], 3) == -0.054 and round(SPT["E014"]["mean_dJ"], 3) == 0.102
assert SPT["E006"]["seeds_favouring_TECO10"] == 0 and SPT["E014"]["seeds_favouring_TECO10"] == 3
SEEDS = {}
for r in csv.DictReader(open(os.path.join(EXT, "paired_sp_teco10.csv"))):
    SEEDS.setdefault(r["context"], []).append(float(r["dJ_SP_minus_TECO10"]))
M = json.load(open(os.path.join(EXT, "sp_dtt_margins_intermediate.json")))
for r in ("None", "U", "L"):        # arterial: SP still better at 1320 in every seed -> change in (1320, 1680]
    assert M[f"Arterial|{r}|1320"]["resolved"] and not any(M[f"Arterial|{r}|1320"]["signs"])
assert not any(M["Arterial|C|1080"]["signs"]) and all(M["Arterial|C|1320"]["signs"])   # exception in (1080, 1320]
assert not all(M["Balanced|L|1080"]["signs"])     # balanced lower stays (720, 1200]
ctx = list(csv.DictReader(open(os.path.join(EXT, "context_table.csv"))))
gain = float(next(c for c in ctx if c["context"] == "E014")["regret_R2"]) - float(next(c for c in ctx if c["context"] == "E014")["regret_R4_full"])
loss = float(next(c for c in ctx if c["context"] == "E006")["regret_R4_full"]) - float(next(c for c in ctx if c["context"] == "E006")["regret_R2"])
assert (round(gain, 3), round(loss, 3)) == (0.102, 0.054)
assert sum(c["choice_R2"] != c["choice_R4_full"] for c in ctx) == 8

prs = Presentation(SRC)
slides = list(prs.slides)
assert len(slides) == 25


# ---------------------------------------------------------------- helpers
def sh(slide, name):
    hits = [s for s in slide.shapes if s.name == name]
    assert len(hits) == 1, (name, len(hits))
    return hits[0]


def set_paras(shape, texts):
    """Replace paragraph texts, keeping each paragraph's first-run formatting."""
    ps = shape.text_frame.paragraphs
    assert len(texts) == len(ps), (shape.name, len(ps), texts)
    for p, t in zip(ps, texts):
        runs = p.runs
        runs[0].text = t
        for r in runs[1:]:
            r._r.getparent().remove(r._r)


def replace_in(shape, old, new):
    done = False
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                done = True
    assert done, (shape.name, old)


def geom(shape, left=None, top=None, width=None, height=None):
    for k, v in (("left", left), ("top", top), ("width", width), ("height", height)):
        if v is not None:
            setattr(shape, k, Emu(round(v * E)))


def next_id(slide):
    return max(int(x) for x in slide.shapes._spTree.xpath(".//p:cNvPr/@id")) + 1


def _xfrm(x, y, w, h):
    return f'<a:xfrm><a:off x="{round(x*E)}" y="{round(y*E)}"/><a:ext cx="{round(w*E)}" cy="{round(h*E)}"/></a:xfrm>'


def _ln(color, w, dash=None):
    if color is None:
        return "<a:ln><a:noFill/></a:ln>"
    d = f'<a:prstDash val="{dash}"/>' if dash else ""
    return f'<a:ln w="{w}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>{d}</a:ln>'


def _run(t, sz, color, b=False, i=False):
    t = t.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<a:r><a:rPr lang="en-GB" sz="{sz}" b="{int(b)}" i="{int(i)}" dirty="0"><a:solidFill><a:srgbClr val="{color}"/>'
            f'</a:solidFill><a:latin typeface="Calibri"/></a:rPr><a:t>{t}</a:t></a:r>')


def add_xml(slide, xml):
    el = parse_xml(f'<root xmlns:p="{NS["p"]}" xmlns:a="{NS["a"]}">{xml}</root>')[0]
    slide.shapes._spTree.append(el)
    return slide.shapes[-1]


def text(slide, name, x, y, w, h, paras, align="l", anchor="t", fill=None, line=None, geomp="rect", lw=12700, dash=None,
         ins=0, spc=92):
    """paras: list of lists of (text, sz_hundredths, color, bold, italic) runs."""
    sid = next_id(slide)
    f = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
    ln = _ln(line, lw, dash) if line else ""
    av = '<a:avLst><a:gd name="adj" fmla="val 18000"/></a:avLst>' if geomp == "roundRect" else "<a:avLst/>"
    body = "".join(f'<a:p><a:pPr algn="{align}"><a:lnSpc><a:spcPct val="{spc*1000}"/></a:lnSpc></a:pPr>'
                   + "".join(_run(*r) for r in runs) + "</a:p>" for runs in paras)
    i = round(ins * E)
    return add_xml(slide, f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
                          f'<p:spPr>{_xfrm(x, y, w, h)}<a:prstGeom prst="{geomp}">{av}</a:prstGeom>{f}{ln}</p:spPr>'
                          f'<p:txBody><a:bodyPr wrap="square" lIns="{i}" rIns="{i}" tIns="0" bIns="0" anchor="{anchor}">'
                          f'<a:noAutofit/></a:bodyPr><a:lstStyle/>{body}</p:txBody></p:sp>')


def shape(slide, name, x, y, w, h, prst="rect", fill=None, line=None, lw=12700, dash=None, adj=None):
    sid = next_id(slide)
    f = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
    av = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>' if adj is not None else "<a:avLst/>"
    return add_xml(slide, f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
                          f'<p:spPr>{_xfrm(x, y, w, h)}<a:prstGeom prst="{prst}">{av}</a:prstGeom>{f}{_ln(line, lw, dash)}'
                          f'</p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody></p:sp>')


def line(slide, name, x, y, w, h, color, lw=9525, dash=None):
    sid = next_id(slide)
    return add_xml(slide, f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
                          f'<p:spPr>{_xfrm(x, y, w, h)}<a:prstGeom prst="line"><a:avLst/></a:prstGeom>{_ln(color, lw, dash)}'
                          f'</p:spPr></p:cxnSp>')


def clone_anim(slide, ref, new):
    """Give shape `new` the same entrance effect as `ref`, as a withEffect in the same click group."""
    t = slide._element.find(P + "timing")
    rid, nid = str(ref.shape_id), str(new.shape_id)
    # the effect's own <p:par> (not its parent list: copying the list duplicated every effect of the stage)
    pars = [c.getparent() for c in t.iter(P + "cTn") if c.get("presetClass") == "entr"
            and any(s.get("spid") == rid for s in c.iter(P + "spTgt"))]
    assert len(pars) == 1, (ref.name, len(pars))
    src = pars[0]
    dup = copy.deepcopy(src)
    top = max(int(c.get("id")) for c in t.iter(P + "cTn"))
    for c in dup.iter(P + "cTn"):
        top += 1
        c.set("id", str(top))
        if c.get("nodeType") == "clickEffect":
            c.set("nodeType", "withEffect")
    for s in dup.iter(P + "spTgt"):
        s.set("spid", nid)
    src.addnext(dup)
    bl = t.find(P + "bldLst")
    if bl is not None:
        for b in list(bl):
            if b.get("spid") == rid:
                if new.has_text_frame and new.text_frame.text.strip():
                    nb = copy.deepcopy(b)
                    nb.set("spid", nid)
                    b.addnext(nb)
                break


def set_notes(slide, text_):
    tf = slide.notes_slide.notes_text_frame
    tf.text = text_


# ---------------------------------------------------------------- deck-wide renumbering (24 -> 25 slides)
for i, s in enumerate(slides, 1):
    for x in s.shapes:
        if x.name == "slide_number":
            set_paras(x, [f"{i:02d} / 25" if i < 10 and x.text_frame.text.startswith("0") else f"{i} / 25"])

s2 = slides[1]
set_paras(sh(s2, "stop_slides5"), ["slides 19–23"])
set_paras(sh(s2, "stop_slides6"), ["slide 24"])

# ---------------------------------------------------------------- slide 13: observed switch intervals
s13 = slides[12]
X13 = lambda q: 6.55 + (q - 720) * 0.0053125          # interval axis: 720 -> 6.55, 1680 -> 11.65
geom(sh(s13, "int_b1"), left=X13(1320), width=X13(1680) - X13(1320))
geom(sh(s13, "int_t1"), left=X13(1320), width=X13(1680) - X13(1320))
set_paras(sh(s13, "int_t1"), ["1,320–1,680"])
geom(sh(s13, "int_e10"), left=X13(1320) - 0.07)
geom(sh(s13, "int_b2"), left=X13(1080), width=X13(1320) - X13(1080))
geom(sh(s13, "int_t2"), left=X13(1080) - 0.05, width=X13(1320) - X13(1080) + 0.10)
set_paras(sh(s13, "int_t2"), ["1,080–1,320"])
geom(sh(s13, "int_e20"), left=X13(1080) - 0.07)
geom(sh(s13, "int_e21"), left=X13(1320) - 0.07)
exc = text(s13, "int_x2", X13(720), 6.11, X13(1080) - X13(720) - 0.12, 0.32,
           [[("exception", 1400, CORAL, False, True)]], align="r", anchor="ctr")
clone_anim(s13, sh(s13, "int_t2"), exc)
for q in (1080, 1320):                                 # validation levels: hollow rings on the axis + small labels
    ring = shape(s13, f"int_pt{q}", X13(q) - 0.07, 6.53, 0.14, 0.14, "ellipse", fill="FFFFFF", line=NAVY, lw=15875)
    lab = text(s13, f"int_q{q}", X13(q) - 0.40, 6.69, 0.80, 0.30, [[(f"{q:,}", 1300, GREY, False, False)]],
               align="ctr", anchor="t")
    clone_anim(s13, sh(s13, "int_pt1200"), ring)
    clone_anim(s13, sh(s13, "int_q1200"), lab)
set_paras(sh(s13, "footer_source"), ["Observed normalised cost, mean of 3 paired seeds. Intervals combine the "
                                     "sampled levels with 1,080 and 1,320 veh/h (hollow rings: 144 runs, new seeds)."])
n = slides[12].notes_slide.notes_text_frame.text
n = n.replace("[CLICK 2] Across demand, the change from S-P to D-T-T moves up one interval under arterial priority in three "
              "of four restriction settings; the central restriction is the exception. These are intervals between sampled "
              "levels, not exact switch points.",
              "[CLICK 2] Across demand, the change from S-P to D-T-T moves up under arterial priority in three of four "
              "restriction settings: with the two validation levels, it lies between thirteen-twenty and sixteen-eighty. The "
              "central restriction is the exception, between ten-eighty and thirteen-twenty. These are intervals, not exact "
              "switch points.")
n = n.replace("Six contexts are exact SP = TECO10 ties, all under arterial priority.",
              "Six contexts are exact SP = TECO10 ties, all under arterial priority. Validation at 1,080 and 1,320 veh/h "
              "(new seeds 8201-8203): the three arterial intervals and the central exception are resolved at both ends; the "
              "balanced intervals stay 720-1,200 because at 1,080 one of three seeds still favours SP in three of four cells.")
assert "thirteen-twenty" in n and "8201-8203" in n
set_notes(s13, n)

# ---------------------------------------------------------------- slide 14: R2 thresholds
s14 = slides[13]
X14 = lambda q: 4.84 + (q - 720) * 0.007               # 720 -> 4.84, 1680 -> 11.56
geom(sh(s14, "obs1"), left=X14(1320), width=X14(1680) - X14(1320))
geom(sh(s14, "obs1_t0"), left=X14(1320))
geom(sh(s14, "obslab1"), left=X14(1320) - 0.10, width=12.80 - X14(1320) + 0.10)
set_paras(sh(s14, "obslab1"), ["observed change: 1,320–1,680 (3 of 4)"])
geom(sh(s14, "exc"), left=X14(1080), width=X14(1320) - X14(1080))
geom(sh(s14, "exc_lab"), left=3.95, width=X14(1320) - 0.20 - 3.95)
sh(s14, "exc_lab").text_frame.paragraphs[0].alignment = 3   # right
set_paras(sh(s14, "exc_lab"), ["central restriction: 1,080–1,320"])
tick = line(s14, "exc_t0", X14(1080), 5.63, 0, 0.20, CORAL, 25400)
clone_anim(s14, sh(s14, "exc"), tick)
for row, y, ly in ((0, 2.76, 2.90), (1, 5.11, 5.25)):
    for q in (1080, 1320):
        ring = shape(s14, f"pt{row}_{q}", X14(q) - 0.08, y, 0.16, 0.16, "ellipse", fill="FFFFFF", line=NAVY, lw=15875)
        lab = text(s14, f"ptl{row}_{q}", X14(q) - 0.40, ly, 0.80, 0.30, [[(f"{q:,}", 1300, GREY, False, False)]],
                   align="ctr")
        if row == 1:
            clone_anim(s14, sh(s14, "pt1_1200"), ring)
            clone_anim(s14, sh(s14, "ptl1_1200"), lab)
set_paras(sh(s14, "caveat"), ["SP at or below the threshold, DTT above. Both fitted thresholds lie inside the observed "
                              "changes."])
set_paras(sh(s14, "footer_source"), ["R2 fitted on training contexts; the same thresholds are selected in all 24 folds. "
                                     "Hollow rings: validation levels (new seeds)."])
n = s14.notes_slide.notes_text_frame.text
n = n.replace("Both thresholds are fitted; the regimes are observed at three demand levels only.",
              "Both thresholds are fitted on three demand levels. The validation levels, ten-eighty and thirteen-twenty, "
              "place the observed change above thirteen-twenty in three of four settings, so the fitted fourteen-forty "
              "lies inside it.")
assert "fourteen-forty" in n
set_notes(s14, n)

# ---------------------------------------------------------------- new slide 22: frozen selectors at two new levels
s22 = slides[21]
keep = {"title", "footer_source", "slide_number"}
for x in list(s22.shapes):
    if x.name not in keep and not x.name.startswith("nav_"):
        x._element.getparent().remove(x._element)
set_paras(sh(s22, "title"), ["Frozen selectors hold at two new demand levels"])
set_paras(sh(s22, "footer_source"), ["Validation: 16 new contexts, seeds 8201–8203; selectors fixed on the 24 original "
                                     "contexts before any new run. Regret against the best of SP, DTT and TECO10."])
text(s22, "val_sub", 0.60, 1.55, 12.10, 0.36,
     [[("1,080 and 1,320 veh/h × 4 restrictions × 2 signal plans × 3 policies × 3 new seeds: ", 1600, GREY),
       ("144 runs, all valid", 1600, TEAL, True)]])
# left panel: mean regret
text(s22, "reg_head", 0.60, 2.05, 5.90, 0.40, [[("Mean regret on the 16 new contexts", 1900, NAVY, True)]])
X0, K = 3.05, 50.0                                     # bar origin (in), inches per regret unit
for v in (0.025, 0.05):
    line(s22, f"rg{v}", X0 + v * K, 2.55, 0, 2.05, GRID)
    text(s22, f"rt{v}", X0 + v * K - 0.45, 4.66, 0.90, 0.28, [[(f"{v:g}", 1300, GREY)]], align="ctr")
text(s22, "rt0", X0 - 0.45, 4.66, 0.90, 0.28, [[("0", 1300, GREY)]], align="ctr")
rows = [("Fixed DTT", f"lowest cost in {LOW['fixed']} of 16", REG["fixed"], AMBER),
        ("Rule R2", f"lowest cost in {LOW['R2']} of 16", REG["R2"], TEAL),
        ("Tree R4", f"{LOW['R4_full']} of 16 · lookup rule identical", REG["R4_full"], TEAL)]
for k, (lab, sub, v, col) in enumerate(rows):
    y = 2.62 + k * 0.68
    text(s22, f"rl{k}", 0.60, y - 0.04, 2.35, 0.62, [[(lab, 1800, NAVY, True)], [(sub, 1250, GREY)]])
    shape(s22, f"rb{k}", X0, y, v * K, 0.46, fill=col)
    text(s22, f"rv{k}", X0 + v * K + 0.10, y - 0.04, 1.20, 0.54, [[(f"{v:.5f}", 2200, INK, True)]], anchor="ctr")
line(s22, "raxis", X0, 2.55, 0, 2.05, LGREY, 19050)
text(s22, "rax_lab", X0 - 0.45, 4.92, 3.60, 0.28, [[("mean regret (normalised cost units)", 1300, GREY)]])
# right panel: SP - TECO10 under arterial priority
text(s22, "gap_head", 6.95, 2.05, 5.80, 0.40, [[("TECO10 against SP, arterial priority", 1900, NAVY, True)]])
XL, XR, VMIN, VMAX = 8.25, 12.55, -0.10, 0.15
XG = lambda v: XL + (v - VMIN) / (VMAX - VMIN) * (XR - XL)
for v in (-0.1, 0.0, 0.1):
    for k in (0, 1):                                   # vertical guides as short segments per row, clear of the labels
        line(s22, f"gg{v}_{k}", XG(v), 3.05 + k * 1.05 - 0.22, 0, 0.44, LGREY if v == 0 else GRID,
             15875 if v == 0 else 9525, None if v == 0 else "dash")
    text(s22, f"gt{v}", XG(v) - 0.45, 4.66, 0.90, 0.28, [[(f"{v:+.1f}".replace("-", "−") if v else "0", 1300, GREY)]], align="ctr")
text(s22, "gax_lab", XL - 0.30, 4.92, 4.90, 0.28,
     [[("J(SP) − J(TECO10):  ", 1300, GREY), ("← SP better", 1300, SPC, True), ("   ", 1300, GREY),
       ("TECO10 better →", 1300, TECOC, True)]], align="ctr")
for k, (q, cid) in enumerate(((1080, "E006"), (1320, "E014"))):
    yc = 3.05 + k * 1.05
    text(s22, f"gl{k}", 6.95, yc - 0.20, 1.20, 0.40, [[(f"{q:,} veh/h", 1600, NAVY, True)]], anchor="ctr")
    line(s22, f"gr{k}", XL, yc, XR - XL, 0, GRID)
    shape(s22, f"gtie{k}", XG(0) - 0.13, yc - 0.13, 0.26, 0.26, "ellipse", fill=GREY, line="FFFFFF", lw=19050)
    text(s22, f"gtl{k}", XG(0) - 0.65, yc - 0.50, 1.30, 0.28, [[("3 exact ties", 1250, GREY)]], align="ctr")
    m = SPT[cid]["mean_dJ"]
    line(s22, f"gm{k}", XG(m), yc - 0.20, 0, 0.40, CORAL, 38100)          # mean of the three seeds
    for j, v in enumerate(sorted(SEEDS[cid])):
        shape(s22, f"gs{k}_{j}", XG(v) - 0.075, yc - 0.075, 0.15, 0.15, "ellipse", fill=CORAL, line="FFFFFF", lw=9525)
    desc = ("central: SP better in 3 of 3 seeds" if m < 0 else "central: TECO10 better in 3 of 3; DTT best")
    text(s22, f"gml{k}", XL - 0.05, yc + 0.22, XR - XL + 0.10, 0.28,
         [[(f"mean {m:+.3f}".replace("-", "−") + "  ", 1300, CORAL, True), (desc, 1300, INK)]],
         align="l" if m < 0 else "r")
text(s22, "gkey", 6.95, 4.64, 1.15, 0.50,
     [[("dots: 3 seeds", 1150, GREY, False, True)], [("bar: their mean", 1150, GREY, False, True)]])
# take-away boxes
shape(s22, "tk_box0", 0.60, 5.45, 5.95, 1.25, "roundRect", fill="FFFFFF", line=GRID, adj=12000)
text(s22, "tk_txt0", 0.85, 5.55, 5.50, 1.10,
     [[("Selection still pays", 1800, NAVY, True)],
      [(f"regret {REG['R4_full']:.3f}–{REG['R2']:.3f} against {REG['fixed']:.3f} for fixed DTT; fixed DTT is near-optimal "
        f"under balanced timing only ({S['balanced_8']['fixed']['mean_regret']:.4f} vs "
        f"{S['arterial_8']['fixed']['mean_regret']:.4f})", 1500, INK)]])
shape(s22, "tk_box1", 6.80, 5.45, 5.95, 1.25, "roundRect", fill=PANEL, line=GRID, adj=12000)
text(s22, "tk_txt1", 7.05, 5.55, 5.50, 1.10,
     [[("TECO10 adds little", 1800, NAVY, True)],
      [(f"it changes 8 tree decisions but outcomes in 2 contexts: one gain of {gain:.3f}, partly offset by one loss "
        f"of {loss:.3f}", 1500, INK)]])
NOTES22 = (
    "SLIDE 22 / 25  |  Unseen demand  |  planned 0:35, ends at 13:18  |  clicks: 0  |  pauses: 0\n"
    "SCRIPT: We then tested the rules at demands they had not seen: ten-eighty and thirteen-twenty vehicles per hour, all "
    "eight restriction and signal settings, three new seeds, one hundred and forty-four runs, all valid. The selectors were "
    "frozen beforehand. Fixed D-T-T has a mean regret of zero point zero five; the two-threshold rule, zero point zero one "
    "three; the tree, zero point zero one. On the right, TECO-ten under arterial priority: it ties S-P in six of eight "
    "contexts. Its one gain is partly offset by one loss.\n"
    "IF ASKED: Lowest-cost choices: fixed DTT 8, R2 14, tree 13 of 16. Central restriction, 1,080 veh/h: SP 28 s faster and "
    "71 g CO2 lower than TECO10 per vehicle in all three seeds, so the tree loses 0.054 against R2. Central restriction, "
    "1,320 veh/h: TECO10 33 s faster and 182 g lower than SP, but DTT is best there (tree regret 0.080, R2 0.183). A "
    "three-policy lookup rule by signal plan and demand interval (960 / 1,440 veh/h) reproduces all 16 tree decisions. "
    "Before the campaign, the three archived runs of D014 (seed 8101) were replayed and reproduced exactly.")
set_notes(s22, NOTES22)

# ---------------------------------------------------------------- slide 23 (was 22): scope of the evidence
s23 = slides[22]
set_paras(sh(s23, "ev_head"), ["Evidence at three sampled demand levels, checked at two more"])
set_paras(sh(s23, "ev_sub"), ["8 contexts × 3 paired seeds per level; 1,080 and 1,320 veh/h checked with 144 new-seed runs"])
XA = lambda q: 1.40 + q * 0.004583                     # 720 -> 4.70, 1200 -> 6.90, 1680 -> 9.10
for nm, q in (("nt_mid1", 1080), ("nt_mid2", 1320)):
    set_paras(sh(s23, nm), [f"checked at {q:,}"])
    t = sh(s23, nm)
    t.fill.solid(); t.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
    t.line.color.rgb = RGBColor.from_string(NAVY); t.line.width = Emu(12700)
for q in (1080, 1320):
    shape(s23, f"pv{q}", XA(q) - 0.11, 3.75 - 0.11, 0.22, 0.22, "ellipse", fill="FFFFFF", line=NAVY, lw=19050)
    line(s23, f"pvl{q}", XA(q), 3.06, 0, 0.58, NAVY, 9525, "dash")
set_paras(sh(s23, "nexttxt1"), ["What it does not", "demands beyond the sampled range, other networks, partial "
                                "compliance, en-route rerouting"])
n = ("SLIDE 23 / 25  |  Unseen demand  |  planned 0:30, ends at 13:48  |  clicks: 0  |  pauses: 0\n"
     "SCRIPT: So what can this benchmark establish? Three sampled demand levels on one synthetic network, now checked at two "
     "intermediate levels. There, we see when the preferred policy changes and what selection recovers. Routes are assigned "
     "at departure, with full compliance. Demands beyond the sampled range and other networks are untested; a fixed fallback "
     "is a proposal to test.\n"
     + s23.notes_slide.notes_text_frame.text.split("\n", 2)[2])
assert n.split("\n")[2].startswith("IF ASKED")
set_notes(s23, n)

# ---------------------------------------------------------------- slide 24 (was 23): conclusion
s24 = slides[23]
set_paras(sh(s24, "find1"), ["What switching is worth", "two fitted thresholds close 79.9% of the gap (−13.00\xa0s, "
                             "−30.71\xa0g CO₂ per vehicle vs fixed DTT); frozen, they hold at 1,080 and 1,320\xa0veh/h."])
set_paras(sh(s24, "next0"), ["demand beyond 1,680 veh/h"])
for nm in ("fnum2", "find2"):
    geom(sh(s24, nm), top=sh(s24, nm).top / E + 0.15)
set_paras(sh(s24, "footer_source"), ["Scope: a single synthetic-network benchmark: one primary O–D pair, three sampled demand "
                                     "levels plus two validation levels, three paired seeds."])
n = s24.notes_slide.notes_text_frame.text
n = n.replace("SLIDE 23 / 24  |  Conclusion  |  planned 0:36, ends at 13:53", "SLIDE 24 / 25  |  Conclusion  |  planned 0:36, ends at 14:24")
n = n.replace("Switching closes about eighty percent of the decision gap inside the grid.",
              "Switching closes about eighty percent of the decision gap inside the grid, and the frozen rules hold at two new "
              "intermediate levels.")
n = n.replace("Next, we would validate on a finer demand grid, a calibrated network, and a tested fallback.",
              "Next, we would validate beyond the sampled range, on a calibrated network, and with a tested fallback.")
n = re.sub(r"IF ASKED: A finer demand grid needs 144 additional simulations.*",
           "IF ASKED: The finer demand grid has been run: 144 simulations at 1,080 and 1,320 veh/h (8 restriction/plan "
           "combinations x 3 portfolio policies x 3 new paired seeds), all valid; slide 22 gives the results.", n)
assert "14:24" in n and "slide 22 gives" in n and "beyond the sampled range" in n
set_notes(s24, n)

# ---------------------------------------------------------------- notes headers: slide numbers and end times
s25 = slides[24]
n = s25.notes_slide.notes_text_frame.text
n = n.replace("SLIDE 24 / 24  |  Closing  |  planned 0:07, ends at 14:00", "SLIDE 25 / 25  |  Closing  |  planned 0:07, ends at 14:31")
assert "14:31" in n
set_notes(s25, n)
for i, s in enumerate(slides[:21], 1):
    tf = s.notes_slide.notes_text_frame
    old = tf.text
    new = re.sub(r"^SLIDE (\d\d) / 24", lambda m: f"SLIDE {m.group(1)} / 25", old)
    assert new != old, i
    first = tf.paragraphs[0]
    assert first.runs and "/ 24" in first.runs[0].text, i
    first.runs[0].text = first.runs[0].text.replace("/ 24", "/ 25")
for i, s in enumerate(slides, 1):
    h = s.notes_slide.notes_text_frame.text.split("\n")[0]
    assert h.startswith(f"SLIDE {i:02d} / 25"), (i, h)

prs.save(OUT)
print("saved", OUT)
