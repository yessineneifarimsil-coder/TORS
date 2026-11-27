"""Build the redesigned TORS'26 deck (run from presentation_TORS26_redesign/source).

Outputs (build/):
  TORS26_Conference_Redesigned.pptx   30 slides in physical order 01-23, A1-A6 (hidden), 24; native click builds,
                                      Morph/Fade, notes, links, sections, custom shows "Full talk 11:00" and
                                      "Short route 7:30" (both end on 24)
  TORS26_Final_States.pptx            same slides drawn in their final build state, annexes visible (PDF source)
  states/*.pptx                       initial and intermediate build states; Morph previews
  timing.json, animation_map.json
"""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx.oxml.ns import qn
import pptlib
from pptlib import Deck, finalize
import scenes
from scenes import PHYS, TALK, ANNEX, FUNCS, ORDER, SECTION_LIST, SHORT
from notes import FULL, SHORT as SHORT_TXT, BACKUP

ROOT = scenes.ROOT
OUT = os.path.join(ROOT, "build")
os.makedirs(os.path.join(OUT, "states"), exist_ok=True)
WPS = 1.85                                  # ~110 spoken words per minute
T_CLICK, T_PAUSE, T_TRANS = 1.0, 2.5, 1.5
CUSTOM_SHOWS = [("Full talk 11:00", TALK), ("Short route 7:30", SHORT)]
RETURN = {"A1": "05, 07, 08 or 17", "A2": "11 or 12", "A3": "10, 13, 16 or 18", "A4": "20 or 21", "A5": "09", "A6": "22"}


def words(t):
    return len(re.sub(r"\[(CLICK \d+|PAUSE)\]", " ", t).split())


def seconds(t):
    return words(t) / WPS + T_CLICK * len(re.findall(r"\[CLICK", t)) + T_PAUSE * t.count("[PAUSE]") + T_TRANS


def mmss(s):
    s = int(round(s)); return f"{s // 60}:{s % 60:02d}"


def timing_table():
    rows, tf, ts = [], 0.0, 0.0
    for lb in TALK:
        f = seconds(FULL[lb]); tf += f
        sh = lb in SHORT_TXT
        s = seconds(SHORT_TXT[lb]) if sh else 0.0; ts += s
        rows.append(dict(label=lb, full_words=words(FULL[lb]), full_s=round(f, 1), full_end=round(tf, 1),
                         short_words=words(SHORT_TXT[lb]) if sh else 0, short_s=round(s, 1),
                         short_end=round(ts, 1) if sh else None, clicks_full=len(re.findall(r"\[CLICK", FULL[lb])),
                         clicks_short=len(re.findall(r"\[CLICK", SHORT_TXT[lb])) if sh else 0))
    return rows


def make_notes(D, rows):
    byl = {r["label"]: r for r in rows}
    for lb in PHYS:
        if lb in ANNEX:
            q, a = BACKUP[lb]
            D.notes[lb] = (f"{lb}  |  hidden question slide, shown only if asked  |  ‹ back returns to the slide you came "
                           f"from (usually 24 or {RETURN[lb]}); 'closing 24' jumps to the thank-you slide\n"
                           f"LIKELY QUESTION: {q}\nANSWER (20–30 s): {a}")
            continue
        r = byl[lb]
        n = int(lb[1:])
        nclk = len(set(a["click"] for a in D.anims.get(lb, [])))
        head = (f"SLIDE {n:02d} / 24  |  full route {mmss(r['full_s'])}, ends at {mmss(r['full_end'])}  |  clicks: {nclk}")
        head += (f"  |  7:30 route {mmss(r['short_s'])}, ends at {mmss(r['short_end'])}" if lb in SHORT_TXT
                 else "  |  not in the 7:30 route")
        body = f"{head}\nFULL ROUTE: {FULL[lb]}\n"
        body += f"7:30 ROUTE: {SHORT_TXT[lb]}" if lb in SHORT_TXT else "7:30 ROUTE: slide not shown."
        D.notes[lb] = body


def build(mode, rows=None):
    D = Deck(mode=mode)
    for fn in ORDER:
        fn(D)
    if rows is not None:
        make_notes(D, rows)
    finalize(D, SECTION_LIST, CUSTOM_SHOWS)
    cp = D.prs.core_properties
    cp.title = "Regime-Dependent Selection of Urban Routing Policies"
    cp.subject = "IC_TORS'26, submission 769337"
    cp.author = "M. Y. Naifar, A. Frikha, N. Farhi"
    return D


def build_states(seq, path):
    D = Deck(mode="state")
    for lb, st in seq:
        D.steps[lb] = st
        FUNCS[lb](D)
    D.resolve_links()
    pptlib.set_theme_fonts(D.prs)
    D.prs.save(path)


def morph_frames(a_pptx, a_idx, b_pptx, b_idx, ts, path):
    """Review preview of a Morph: shapes sharing a !! name are interpolated in position and size; other shapes
    of A are shown for t < .5 and those of B for t >= .5. Not PowerPoint's renderer."""
    from pptx import Presentation
    A = Presentation(a_pptx).slides[a_idx]
    B = Presentation(b_pptx).slides[b_idx]
    na = {sh.name: sh for sh in A.shapes if sh.name.startswith("!!")}
    nb = {sh.name: sh for sh in B.shapes if sh.name.startswith("!!")}
    out = Presentation()
    out.slide_width, out.slide_height = pptlib.E(pptlib.W), pptlib.E(pptlib.H)
    for t in ts:
        s = out.slides.add_slide(out.slide_layouts[6])
        base = A if t < 0.5 else B
        s.background.fill.solid(); s.background.fill.fore_color.rgb = base.background.fill.fore_color.rgb
        tree = s.shapes._spTree
        for sh in base.shapes:
            if sh.shape_type == 13:
                continue
            el = copy.deepcopy(sh._element)
            for h in el.iter(qn("a:hlinkClick")):
                h.getparent().remove(h)
            if sh.name in na and sh.name in nb:
                a, b = na[sh.name], nb[sh.name]
                off = el.find(".//" + qn("a:off")); ext = el.find(".//" + qn("a:ext"))
                if off is not None and ext is not None:
                    off.set("x", str(int(a.left + (b.left - a.left) * t))); off.set("y", str(int(a.top + (b.top - a.top) * t)))
                    ext.set("cx", str(int(a.width + (b.width - a.width) * t)))
                    ext.set("cy", str(int(a.height + (b.height - a.height) * t)))
            tree.append(el)
        lab = s.shapes.add_textbox(pptlib.E(0.3), pptlib.E(7.12), pptlib.E(7), pptlib.E(0.3))
        lab.text_frame.text = f"Morph preview (linear approximation, not PowerPoint), t = {t:.2f}"
        lab.text_frame.paragraphs[0].runs[0].font.size = pptlib.Pt(11)
    out.save(path)


def anim_registry(D):
    reg = {}
    for lb in PHYS:
        clicks = {}
        for a in D.anims.get(lb, []):
            clicks.setdefault(a["click"], []).append(dict(name=a["name"], kind=a["kind"], delay=a["delay"], dur=a["dur"],
                                                          **({"dx_in": a["dx"], "dy_in": a["dy"]} if a["kind"] == "motion" else {})))
        reg[lb] = dict(transition=D.trans[lb], clicks=clicks, hidden=D.hidden.get(lb, False))
    return reg


if __name__ == "__main__":
    rows = timing_table()
    json.dump(rows, open(os.path.join(OUT, "timing.json"), "w"), indent=1)
    A = build("anim", rows=rows)
    A.prs.save(os.path.join(OUT, "TORS26_Conference_Redesigned.pptx"))
    json.dump(anim_registry(A), open(os.path.join(OUT, "animation_map.json"), "w"), indent=1)
    F = build("state", rows=rows)
    F.prs.save(os.path.join(OUT, "TORS26_Final_States.pptx"))
    seqs = {
        "cover_outline": [("s01", 0), ("s02", 0)],
        "demand_hook": [("s03", 0), ("s03", 1), ("s03", 2), ("s03", 3)],
        "grid_to_interval": [("s07", 0), ("s07", 1), ("s07", 2), ("s11", 0), ("s11", 1), ("s11", 2), ("s11", 3),
                             ("s12", 0), ("s12", 1), ("s12", 2), ("s13", 0), ("s13", 1)],
        "cell_then_row": [("s14", 0), ("s14", 1), ("s19", 0), ("s19", 1)],
        "choice_to_regret": [("s15", 0), ("s15", 1), ("s15", 2), ("s15", 3), ("s16", 0), ("s16", 1), ("s16", 2)],
        "r2_r4_holdout": [("s18", 0), ("s18", 1), ("s18", 2), ("s20", 0), ("s20", 1), ("s20", 2)],
        "conclusion_closing": [("s23", 0), ("s24", 0)],
        "all_initial": [(lb, 0) for lb in TALK],
    }
    for k, seq in seqs.items():
        build_states(seq, os.path.join(OUT, "states", f"{k}.pptx"))
    fp = os.path.join(OUT, "TORS26_Final_States.pptx")
    ini = os.path.join(OUT, "states", "all_initial.pptx")
    pidx = {lb: i for i, lb in enumerate(PHYS)}
    tidx = {lb: i for i, lb in enumerate(TALK)}
    for a, b, ts in (("s01", "s02", [0.0, 0.5, 1.0]), ("s02", "s03", [0.0, 0.5, 1.0]),
                     ("s11", "s12", [0.0, 0.25, 0.5, 0.75, 1.0]), ("s23", "s24", [0.0, 0.5, 1.0])):
        morph_frames(fp, pidx[a], ini, tidx[b], ts, os.path.join(OUT, "states", f"morph_{a}_{b}.pptx"))
        seqs[f"morph_{a}_{b}"] = [(f"{a}>{b}", t) for t in ts]
    json.dump(seqs, open(os.path.join(OUT, "states", "sequences.json"), "w"), indent=1)
    tf = rows[-1]["full_end"]; tsh = [r for r in rows if r["short_end"]][-1]["short_end"]
    print(f"full {sum(r['full_words'] for r in rows)} words {mmss(tf)} | short {sum(r['short_words'] for r in rows)} words "
          f"{mmss(tsh)} | clicks full {sum(len(set(a['click'] for a in A.anims[lb])) for lb in TALK)}, short "
          f"{sum(len(set(a['click'] for a in A.anims[lb])) for lb in SHORT)}")
