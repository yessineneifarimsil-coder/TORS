"""Opening-composition study (brief: compare a network-led and a policy-comparison treatment at full size).
  A  network-led: one anchored network, demand changes, SP/DTT delays revealed beside it (used as slide 02)
  B  comparison-led: the same network drawn twice, one panel per policy, delays under each panel
Writes build/prototypes/opening_A_vs_B.pptx (final states, rendered by render.py-compatible tools)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptlib import Deck, C, MSO_SHAPE, set_theme_fonts, text, line, box, sym
import scenes

OUT = os.path.join(scenes.ROOT, "build", "prototypes")
os.makedirs(OUT, exist_ok=True)


def variant_b(D):
    D.slide("B", dark=True)
    text(D, 0.6, 0.35, 8, 0.3, "PROTOTYPE B  ·  comparison-led opening (not used)", size=13, bold=True, color=C["d_teal"],
         name="kicker")
    text(D, 0.6, 0.7, 12.1, 0.7, "Same network at 1,680 veh/h, two routing policies", size=30, bold=True,
         font=scenes.HEAD, color=C["d_text"], name="title")
    for k, (pol, val, col, desc) in enumerate((("SP", "447.5 s", C["d_sp"], "shortest path"),
                                               ("DTT", "6.3 s", C["d_dtt"], "lowest estimated travel time"))):
        x0 = 0.6 + k * 6.25
        box(D, x0, 1.65, 5.9, 5.1, fill=C["navy2"], line=col, lw=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05,
            name=f"panel{k}")
        cols = [x0 + 1.25 + j * 1.15 for j in range(4)]
        rows = [2.45, 3.25, 4.05]
        scenes.network(D, cols, rows, ox=x0 + 0.55, dx_=x0 + 5.35, jsz=0.16, dark=True, lw=1.5, prefix=f"n{k}_")
        if pol == "SP":
            line(D, x0 + 0.75, rows[1], x0 + 5.15, rows[1], col, 4.0, name="sp_route")
        sym(D, pol, x0 + 0.55, 4.85, 0.36, dark=True, name=f"sym{k}")
        text(D, x0 + 0.85, 4.62, 2.5, 0.45, pol, size=22, bold=True, color=col, name=f"pol{k}")
        text(D, x0 + 0.4, 5.2, 5.2, 0.8, val, size=44, bold=True, color=C["d_text"], name=f"val{k}")
        text(D, x0 + 0.4, 6.0, 5.2, 0.6, ["mean entry delay", desc], size=13, color=C["d_muted"], name=f"desc{k}")


if __name__ == "__main__":
    D = Deck(mode="state")
    scenes.s02(D)          # A: the chosen network-led composition, final build state
    variant_b(D)
    D.resolve_links()
    set_theme_fonts(D.prs)
    D.prs.save(os.path.join(OUT, "opening_A_vs_B.pptx"))
    print("saved", os.path.join(OUT, "opening_A_vs_B.pptx"))
