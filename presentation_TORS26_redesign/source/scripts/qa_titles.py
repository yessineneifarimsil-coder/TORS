"""Measure every slide title with the metric-compatible fallback fonts (Caladea = Cambria metrics, Carlito =
Calibri metrics) and report the width used in its box. Writes build/qa/title_fit.md."""
import os, sys
from PIL import ImageFont
from pptx import Presentation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import PHYS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = {("Cambria", True): "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf",
        ("Calibri", True): "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"}
prs = Presentation(os.path.join(ROOT, "build", "TORS26_Final_States.pptx"))
rows, worst = [], 0
for lb, s in zip(PHYS, prs.slides):
    for sh in s.shapes:
        if sh.name in ("title", "thanks", "paper_title") and sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                runs = p.runs
                if not runs:
                    continue
                size = runs[0].font.size.pt
                f = ImageFont.truetype(FONT[(runs[0].font.name, True)], int(size * 10))
                w_in = sum(f.getlength(r.text) for r in runs) / 10 / 72
                box = sh.width / 914400
                lines = -(-w_in // box)
                ratio = w_in / box
                rows.append((lb, sh.name, "".join(r.text for r in runs)[:60], size, round(w_in, 2), round(box, 2), int(lines)))
                if sh.name == "title":
                    worst = max(worst, ratio)
md = ["# Title fit with fallback fonts (Caladea / Carlito)", "", "| Slide | Shape | Text | pt | width in | box in | lines |",
      "|---|---|---|---:|---:|---:|---:|"] + [f"| {a} | {b} | {c} | {d:g} | {e} | {f_} | {g} |" for a, b, c, d, e, f_, g in rows]
md += ["", f"Largest title width / box width: {worst:.2f} (≤ 1.00 means one line)."]
open(os.path.join(ROOT, "build", "qa", "title_fit.md"), "w").write("\n".join(md) + "\n")
print(md[-1]); print([r for r in rows if r[0] == "A4" or r[6] > 1])
