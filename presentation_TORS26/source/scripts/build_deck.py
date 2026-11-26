"""Build the TORS'26 conference deck.

  python3 scripts/build_deck.py            (run from presentation_TORS26/source)

Outputs (build/):
  TORS26_Conference_Animated.pptx   30 slides, native click animations, Morph/Fade, notes, links, custom shows
  TORS26_Final_States.pptx          same 30 slides drawn in their final build state (source of the static PDF)
  states/*.pptx                     intermediate build states for the documented sequences
  timing.json, animation_map.json   registry dumps used by the QA and the production notes
"""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lxml import etree
from pptx.oxml.ns import qn
import pptlib
from pptlib import Deck, finalize, INF
import scenes
from scenes import ORDER, LABELS, SECTION_LIST, SHORT
from notes import FULL, SHORT as SHORT_TXT, BACKUP

ROOT = scenes.ROOT
OUT = os.path.join(ROOT, "build")
os.makedirs(os.path.join(OUT, "states"), exist_ok=True)

WPS = 1.85         # spoken words per second (about 110 words/min: deliberate conference pace)
T_CLICK, T_PAUSE, T_TRANS = 1.0, 2.5, 1.5
CUSTOM_SHOWS = [("Full talk 11:00", LABELS[:24]), ("Short route 7:30", SHORT)]


def words(t):
    return len(re.sub(r"\[(CLICK \d+|PAUSE)\]", " ", t).split())


def seconds(t):
    return (words(t) / WPS + T_CLICK * len(re.findall(r"\[CLICK", t)) + T_PAUSE * t.count("[PAUSE]") + T_TRANS)


def mmss(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def timing_table():
    rows, tf, ts = [], 0.0, 0.0
    for lb in LABELS[:24]:
        f = seconds(FULL[lb]); tf += f
        s = seconds(SHORT_TXT[lb]) if lb in SHORT_TXT else 0.0; ts += s
        rows.append(dict(label=lb, full_words=words(FULL[lb]), full_s=round(f, 1), full_end=round(tf, 1),
                         short_words=(words(SHORT_TXT[lb]) if lb in SHORT_TXT else 0), short_s=round(s, 1),
                         short_end=(round(ts, 1) if lb in SHORT_TXT else None),
                         clicks_full=len(re.findall(r"\[CLICK", FULL[lb])),
                         clicks_short=(len(re.findall(r"\[CLICK", SHORT_TXT[lb])) if lb in SHORT_TXT else 0)))
    return rows


def make_notes(D, rows):
    byl = {r["label"]: r for r in rows}
    for lb in LABELS:
        if lb.startswith("A"):
            q, a = BACKUP[lb]
            ret = {"A1": 7, "A2": 12, "A3": 18, "A4": 21, "A5": 8, "A6": 23}[lb]
            D.notes[lb] = (f"QUESTION SLIDE {lb}  |  show only if asked  |  the ‹ back link returns to slide {ret}\n"
                           f"LIKELY QUESTION: {q}\nANSWER (20–30 s): {a}")
            continue
        r = byl[lb]
        n = int(lb[1:])
        head = (f"SLIDE {n:02d} / 24  |  full route {mmss(r['full_s'])}, ends at {mmss(r['full_end'])}  |  "
                f"clicks on this slide: {len(set(a['click'] for a in D.anims.get(lb, [])))}")
        if lb in SHORT_TXT:
            head += f"  |  7:30 route {mmss(r['short_s'])}, ends at {mmss(r['short_end'])}"
        else:
            head += "  |  7:30 route: not shown"
        body = f"{head}\nFULL ROUTE: {FULL[lb]}\n"
        body += (f"7:30 ROUTE: {SHORT_TXT[lb]}" if lb in SHORT_TXT else "7:30 ROUTE: this slide is not in the custom show.")
        D.notes[lb] = body


def build(mode, steps=None, rows=None):
    D = Deck(mode=mode, steps=steps or {})
    for fn in ORDER:
        fn(D)
    if rows is not None:
        make_notes(D, rows)
    finalize(D, SECTION_LIST, CUSTOM_SHOWS)
    D.prs.core_properties.title = "Regime-Dependent Selection of Urban Routing Policies"
    D.prs.core_properties.subject = "IC_TORS'26, submission 769337"
    D.prs.core_properties.author = "M. Y. Naifar, A. Frikha, N. Farhi"
    D.prs.core_properties.keywords = "routing policy selection; regret; regime map; SUMO"
    return D


def build_states(seq, path):
    """seq: list of (label, step). One slide per entry, drawn at that click step."""
    D = Deck(mode="state")
    fns = dict(zip(LABELS, ORDER))
    for lb, st in seq:
        D.steps[lb] = st
        fns[lb](D)
    D.resolve_links()
    pptlib.set_theme_fonts(D.prs)
    D.prs.save(path)
    return D


def morph_frames(src_pptx, a_idx, b_idx, ts, path, b_pptx=None):
    """Approximate PowerPoint's Morph between two final-state slides: shapes with the same !! name are
    interpolated in position and size; unmatched shapes of A are shown for t < .5, those of B for t >= .5.
    This is a preview for review only; real Morph rendering must be checked in PowerPoint."""
    from pptx import Presentation
    prs = Presentation(src_pptx)
    prs_b = Presentation(b_pptx) if b_pptx else prs
    A, B = prs.slides[a_idx], prs_b.slides[b_idx]
    def named(sl):
        return {sh.name: sh for sh in sl.shapes if sh.name.startswith("!!")}
    na, nb = named(A), named(B)
    out = Presentation()
    out.slide_width, out.slide_height = prs.slide_width, prs.slide_height
    blank = out.slide_layouts[6]
    for t in ts:
        s = out.slides.add_slide(blank)
        base = A if t < 0.5 else B
        s.background.fill.solid(); s.background.fill.fore_color.rgb = base.background.fill.fore_color.rgb
        tree = s.shapes._spTree
        for sh in base.shapes:
            el = copy.deepcopy(sh._element)
            if sh.shape_type == 13:     # pictures need their rel; skip in previews
                continue
            for h in el.iter(qn("a:hlinkClick")):
                h.getparent().remove(h)
            if sh.name in na and sh.name in nb:
                a, b = na[sh.name], nb[sh.name]
                off = el.find(".//" + qn("a:off")); ext = el.find(".//" + qn("a:ext"))
                if off is not None and ext is not None:
                    off.set("x", str(int(a.left + (b.left - a.left) * t))); off.set("y", str(int(a.top + (b.top - a.top) * t)))
                    ext.set("cx", str(int(a.width + (b.width - a.width) * t))); ext.set("cy", str(int(a.height + (b.height - a.height) * t)))
            tree.append(el)
        lab = s.shapes.add_textbox(pptlib.E(0.3), pptlib.E(7.12), pptlib.E(6), pptlib.E(0.3))
        lab.text_frame.text = f"Morph preview (approximation), t = {t:.2f}"
        lab.text_frame.paragraphs[0].runs[0].font.size = pptlib.Pt(11)
    out.save(path)


def anim_registry(D):
    reg = {}
    for lb in LABELS:
        items = D.anims.get(lb, [])
        clicks = {}
        for a in items:
            clicks.setdefault(a["click"], []).append(dict(name=a["name"], kind=a["kind"], delay=a["delay"], dur=a["dur"],
                                                          **({"dx_in": a["dx"], "dy_in": a["dy"]} if a["kind"] == "motion" else {})))
        reg[lb] = dict(transition=D.trans[lb], clicks=clicks)
    return reg


if __name__ == "__main__":
    rows = timing_table()
    json.dump(rows, open(os.path.join(OUT, "timing.json"), "w"), indent=1)
    A = build("anim", rows=rows)
    A.prs.save(os.path.join(OUT, "TORS26_Conference_Animated.pptx"))
    json.dump(anim_registry(A), open(os.path.join(OUT, "animation_map.json"), "w"), indent=1)
    F = build("state", rows=rows)
    F.prs.save(os.path.join(OUT, "TORS26_Final_States.pptx"))
    # intermediate build states for the documented sequences
    seqs = {
        "opening_reveal": [("s01", 0), ("s02", 0), ("s02", 1), ("s02", 2), ("s02", 3)],
        "context_grid": [("s06", 0), ("s06", 1), ("s06", 2), ("s10", 0), ("s10", 1), ("s10", 2), ("s11", 0), ("s11", 1),
                         ("s12", 0), ("s12", 1), ("s12", 2), ("s13", 0), ("s13", 1), ("s13", 2)],
        "d009_decision": [("s14", 0), ("s14", 1), ("s14", 2), ("s14", 3)],
        "headroom": [("s15", 0), ("s15", 1), ("s15", 2), ("s15", 3)],
        "r2_r4": [("s17", 0), ("s17", 1), ("s17", 2), ("s18", 0), ("s18", 1), ("s18", 2), ("s18", 3)],
        "holdout": [("s19", 0), ("s19", 1), ("s20", 0), ("s20", 1), ("s20", 2), ("s21", 0), ("s21", 1)],
        "all_initial": [(lb, 0) for lb in LABELS[:24]],
    }
    for k, seq in seqs.items():
        build_states(seq, os.path.join(OUT, "states", f"{k}.pptx"))
    seqs["morph_s01_s02"] = [("s01>s02", t) for t in (0.0, 0.5, 1.0)]
    seqs["morph_s10_s11"] = [("s10>s11", t) for t in (0.0, 1.0)]
    seqs["morph_s11_s12"] = [("s11>s12", t) for t in (0.0, 0.25, 0.5, 0.75, 1.0)]
    seqs["morph_s12_s13"] = [("s12>s13", t) for t in (0.0, 0.33, 0.66, 1.0)]
    json.dump(seqs, open(os.path.join(OUT, "states", "sequences.json"), "w"), indent=1)
    fp = os.path.join(OUT, "TORS26_Final_States.pptx")
    i = {lb: n for n, lb in enumerate(LABELS)}
    ini = os.path.join(OUT, "states", "all_initial.pptx")      # Morph lands on the initial build state of B
    for a, b, ts in (("s01", "s02", [0.0, 0.5, 1.0]), ("s10", "s11", [0.0, 1.0]),
                     ("s11", "s12", [0.0, 0.25, 0.5, 0.75, 1.0]), ("s12", "s13", [0.0, 0.33, 0.66, 1.0])):
        morph_frames(fp, i[a], i[b], ts, os.path.join(OUT, "states", f"morph_{a}_{b}.pptx"), b_pptx=ini)
    tot_f = rows[-1]["full_end"]; tot_s = [r for r in rows if r["short_end"]][-1]["short_end"]
    print(f"full route {sum(r['full_words'] for r in rows)} words, {mmss(tot_f)} | short route "
          f"{sum(r['short_words'] for r in rows)} words, {mmss(tot_s)} | main-talk clicks "
          f"{sum(len(set(a['click'] for a in A.anims[lb])) for lb in LABELS[:24])}")
