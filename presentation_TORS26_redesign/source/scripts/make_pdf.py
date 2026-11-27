"""Static PDF: the 30 final build states in physical order (01-23, A1-A6, 24), plus
  * a bookmark outline (talk slides by chapter, 24 · Thank you, then the annex), and
  * internal links copied from the slide hyperlinks: talk-slide annex pills, the A1-A6 bar, the A1-A6 index on 24,
    'closing 24' and '‹ back' (both go to page 30 in a PDF), and an invisible jump on the '23 / 24' number of page 23
    to page 30, so a PDF presenter can skip the annex pages.
Run after render.py (needs build/render/TORS26_Final_States.pdf)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import Fit
from scenes import PHYS, STOPS, CHAPTER, ANNEX_TITLE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "build", "render", "TORS26_Final_States.pdf")
out = os.path.join(ROOT, "build", "TORS26_Conference_Redesigned_Static.pdf")
prs = Presentation(os.path.join(ROOT, "build", "TORS26_Final_States.pptx"))
EMU = 914400
page_of = {lb: i for i, lb in enumerate(PHYS)}
W = PdfWriter()
W.append(src, import_outline=False)
pw, ph = float(W.pages[0].mediabox.width), float(W.pages[0].mediabox.height)
sx, sy = pw / (prs.slide_width / EMU), ph / (prs.slide_height / EMU)


def rect(sh):
    x, y, w, h = sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU
    return (x * sx, ph - (y + h) * sy, (x + w) * sx, ph - y * sy)


n_links = 0
id2lab = {s.slide_id: PHYS[i] for i, s in enumerate(prs.slides)}
for i, s in enumerate(prs.slides):
    for sh in s.shapes:
        tgt = None
        cnv = sh._element.find(".//{http://schemas.openxmlformats.org/presentationml/2006/main}cNvPr")
        hl = cnv.find("{http://schemas.openxmlformats.org/drawingml/2006/main}hlinkClick") if cnv is not None else None
        if hl is not None and "lastslideviewed" in (hl.get("action") or ""):
            tgt = "s24"
        elif sh.click_action.target_slide is not None:
            tgt = id2lab[sh.click_action.target_slide.slide_id]
        if tgt:
            W.add_annotation(page_number=i, annotation=Link(rect=rect(sh), target_page_index=page_of[tgt]))
            n_links += 1
        if PHYS[i] == "s23" and sh.name == "slide_number":
            W.add_annotation(page_number=i, annotation=Link(rect=rect(sh), target_page_index=page_of["s24"]))
            n_links += 1
# bookmarks
parents = {}
for lb in PHYS:
    i = page_of[lb]
    if lb in ("s01", "s02"):
        W.add_outline_item(title={"s01": "01 · Cover", "s02": "02 · Outline"}[lb], page_number=i, fit=Fit.fit())
    elif lb.startswith("s") and lb != "s24":
        c = CHAPTER[int(lb[1:])]
        if c not in parents:
            parents[c] = W.add_outline_item(title=f"{c + 1} · {STOPS[c]}", page_number=i, fit=Fit.fit())
        W.add_outline_item(title=f"{lb[1:]} / 24", page_number=i, parent=parents[c], fit=Fit.fit())
W.add_outline_item(title="24 · Thank you for your attention (skip the annex)", page_number=page_of["s24"], fit=Fit.fit(), bold=True)
ann = W.add_outline_item(title="Annex A1–A6 (question slides)", page_number=page_of["A1"], fit=Fit.fit())
for a, t in ANNEX_TITLE.items():
    W.add_outline_item(title=f"{a} · {t}", page_number=page_of[a], parent=ann, fit=Fit.fit())
W.add_metadata({"/Title": "Regime-Dependent Selection of Urban Routing Policies (IC_TORS'26, 769337)",
                "/Author": "M. Y. Naifar, A. Frikha, N. Farhi"})
W.page_mode = "/UseOutlines"
with open(out, "wb") as f:
    W.write(f)
print(f"{len(W.pages)} pages, {n_links} links, bookmarks written -> {out}")
