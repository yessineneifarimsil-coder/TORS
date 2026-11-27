"""Design study for the signature slides (brief: prototype, compare with the current deck at the same size, choose).
Writes build/prototypes/alternatives.pptx (rejected variants) and build/prototype_*.jpg comparison sheets:
  cover:    current 01            | new 01 (logo band, chosen)   | variant B (dark field, rejected)
  outline:  current (no agenda)   | new 02 route (chosen)         | variant B vertical roadmap (rejected)
  opening:  current 02            | new 03 (chosen)
  analysis: current 11 -> 12      | new 11 (click 3) -> 12 (chosen)
  closing:  current 24            | new 23 + 24 (chosen)
Run after build_deck.py and render.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptlib import Deck, C, MSO_SHAPE, set_theme_fonts, text, line, box
import scenes
from scenes import logos_row, network, stop, STOPS, TEASER, SLIDES_OF, NAVY, TEAL, INK, HEAD
import render

ROOT = scenes.ROOT
OUT = os.path.join(ROOT, "build", "prototypes")
OLD = os.environ.get("BASELINE_RENDER", os.path.join(os.path.dirname(os.path.dirname(ROOT)), "presentation_TORS26",
                                                     "source", "build", "render"))
os.makedirs(OUT, exist_ok=True)


def cover_b(D):
    D.slide("B1", dark=True)
    box(D, 0, 0, 13.333, 1.42, fill=C["white"], name="band")
    logos_row(D, 0.19)
    text(D, 0.6, 1.9, 12.1, 0.36, "IC_TORS’26   ·   SUBMISSION 769337", size=16, bold=True, color=C["d_teal"], name="ev")
    text(D, 0.6, 2.35, 12.1, 1.9, "Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation "
         "Limits in a Signalised Network", size=36, bold=True, font=HEAD, color=C["d_text"], name="t")
    text(D, 0.6, 4.6, 12.1, 0.45, "Mohamed Yessine Naifar ¹ ²     Ahmed Frikha ¹     Nadir Farhi ²", size=21,
         color=C["d_text"], name="a")
    text(D, 0.6, 5.15, 12.1, 0.8, ["¹ OLID Laboratory, ISGIS, University of Sfax, Tunisia",
                                   "² COSYS-GRETTIA, Université Gustave Eiffel, France"], size=17, color=C["d_muted"], name="f")
    text(D, 0.6, 6.9, 12.0, 0.3, "PROTOTYPE B (rejected): dark field, no network", size=12, color=C["d_muted"], name="tag")


def outline_b(D):
    D.slide("B2")
    text(D, 0.6, 0.55, 6.0, 0.9, "Outline", size=40, bold=True, font=HEAD, color=NAVY, name="t")
    x = 3.2
    line(D, x, 1.6, x, 6.75, TEAL, 3.0, name="spine")
    for k, s in enumerate(STOPS):
        y = 1.75 + k * 0.97
        stop(D, x, y + 0.25, 0.6, k + 1, f"s{k}", size=20)
        text(D, x + 0.55, y, 3.6, 0.5, s, size=22, bold=True, color=NAVY, anchor="m", name=f"n{k}")
        text(D, x + 4.3, y, 4.8, 0.5, TEASER[k], size=18, color=INK, anchor="m", name=f"d{k}")
    text(D, 0.6, 6.9, 12.0, 0.3, "PROTOTYPE B (rejected): vertical roadmap", size=12, color=C["grey2"], name="tag")


def side(files, labels, out, width=760):
    render.sheet(files, out, cols=len(files), labels=labels, width=width)


if __name__ == "__main__":
    D = Deck(mode="state")
    cover_b(D); outline_b(D)
    D.resolve_links(); set_theme_fonts(D.prs)
    p = os.path.join(OUT, "alternatives.pptx"); D.prs.save(p)
    pdf = render.to_pdf(p, OUT)
    alt = render.to_png(pdf, os.path.join(OUT, "alt"), 80)
    NEW = os.path.join(ROOT, "build", "render")
    ST = os.path.join(ROOT, "build", "render", "states")
    new = lambda i: os.path.join(NEW, f"slide-{i:02d}.png")
    old = lambda i: os.path.join(OLD, f"slide-{i:02d}.png")
    B = os.path.join(ROOT, "build")
    side([old(1), new(1), alt[0]], ["current 01", "new 01 · chosen", "variant B · rejected"],
         os.path.join(B, "prototype_cover.jpg"))
    side([old(3), new(2), alt[1]], ["current: no agenda (header navigation only)", "new 02 · chosen", "variant B · rejected"],
         os.path.join(B, "prototype_outline.jpg"))
    side([old(2), new(3)], ["current 02 (final state)", "new 03 (final state) · chosen"], os.path.join(B, "prototype_opening.jpg"))
    side([old(11), old(12), os.path.join(ST, "grid_to_interval-07.png"), new(12)],
         ["current 11", "current 12", "new 11 after click 3", "new 12 · chosen"], os.path.join(B, "prototype_analysis.jpg"),
         width=640)
    side([old(24), new(23), new(30)], ["current 24 (conclusion + thanks)", "new 23 · conclusion", "new 24 · closing"],
         os.path.join(B, "prototype_closing.jpg"))
    print("ok")
