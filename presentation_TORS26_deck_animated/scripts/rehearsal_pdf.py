"""Rehearsal script (PDF): one block per talk slide with its picture, planned time, clicks, Morph entry and the spoken
script from the speaker notes; the six hidden backups on the last page.
    python3 scripts/rehearsal_pdf.py deck.pptx render_dir out.pdf
render_dir holds s-01.png ... from scripts/render_all.py (hidden backups included)."""
import html, os, re, subprocess, sys
from PIL import Image
from pptx import Presentation

deck, rdir, out = sys.argv[1:4]
work = os.path.join(os.path.dirname(os.path.abspath(out)), "rehearsal_html")
os.makedirs(work, exist_ok=True)
prs = Presentation(deck)
SL = list(prs.slides)
pngs = sorted(f for f in os.listdir(rdir) if re.fullmatch(r"s-\d+\.png", f))
assert len(pngs) == len(SL), (len(pngs), len(SL))
for k, f in enumerate(pngs, 1):
    Image.open(os.path.join(rdir, f)).convert("RGB").resize((800, 450), Image.LANCZOS).save(
        os.path.join(work, f"t{k:02d}.jpg"), quality=82)


def title(s):
    for x in s.shapes:
        if x.name in ("!!Title", "Text 0") and x.has_text_frame:
            return x.text_frame.text.replace("\n", " ")
    return ""


def morph(s):
    return "p159:morph" in s._element.xml


def fmt(t):
    t = html.escape(t)
    t = t.replace("[CLICK]", '<span class="click">CLICK</span>').replace("[PAUSE]", '<span class="pause">PAUSE</span>')
    return t


blocks = []
for i, s in enumerate(SL[:24], 1):
    lines = s.notes_slide.notes_text_frame.text.split("\n")
    head, body = lines[0], lines[1:]
    m = re.search(r"TIME (\d+:\d+)\s+\|\s+ends at (\d+:\d+)\s+\|\s+clicks: (\d+)\s+\|\s+pauses: (\d+)(.*)", head)
    dur, end, nc, npau, auto = m.groups()
    say, extra = [], []
    for ln in body:
        (extra if ln.startswith(("[IF ASKED]", "SOURCE", "Q&A MAP")) else say).append(ln)
    badges = [f'<span class="b dur">{dur}</span>', f'<span class="b">ends {end}</span>',
              f'<span class="b">{nc} click{"s" if nc != "1" else ""}</span>']
    if npau != "0":
        badges.append(f'<span class="b">{npau} pause{"s" if npau != "1" else ""}</span>')
    if "builds" in auto:
        badges.append('<span class="b">builds by itself</span>')
    if morph(s) and i > 1:
        badges.append(f'<span class="b morph">Morph from {i - 1:02d}</span>')
    say_html = "<br>".join(fmt(x) for x in say if x.strip())
    ex_html = "".join(f'<p class="ex">{fmt(x)}</p>' for x in extra if x.strip())
    blocks.append(f'<section class="blk"><div class="pic"><img src="t{i:02d}.jpg"><div class="n">{i:02d}</div></div>'
                  f'<div class="txt"><h2>{html.escape(title(s))}</h2><div class="badges">{"".join(badges)}</div>'
                  f'<p class="say">{say_html}</p>{ex_html}</div></section>')

backs = "".join(f'<figure><img src="t{k:02d}.jpg"><figcaption>{k:02d} · {html.escape(title(SL[k - 1]))}</figcaption>'
                f'</figure>' for k in range(25, len(SL) + 1))
n_morph = sum(morph(s) for s in SL[1:])
words = sum(len(re.sub(r"\[[^\]]*\]", " ", " ".join(
    l for l in s.notes_slide.notes_text_frame.text.split("\n")[1:]
    if not l.startswith(("[IF ASKED]", "SOURCE", "Q&A MAP")))).split()) for s in SL[:24])
n_clicks = sum(int(re.search(r"clicks: (\d+)", s.notes_slide.notes_text_frame.text).group(1)) for s in SL[:24])
end = re.search(r"ends at (\d+:\d+)", SL[23].notes_slide.notes_text_frame.text).group(1)
css = """
@page { size: A4; margin: 12mm 12mm 14mm 12mm; }
body { font-family: Carlito, Calibri, Arial, sans-serif; color: #0F1B2D; font-size: 10.5pt; margin: 0; }
h1 { font-size: 22pt; margin: 0 0 2mm 0; } h2 { font-size: 12.5pt; margin: 0 0 1.5mm 0; }
.sub { color: #52627A; margin: 0 0 6mm 0; }
.blk { display: flex; gap: 5mm; padding: 4mm 0; border-top: 0.4pt solid #D5DCE6; break-inside: avoid; }
.pic { position: relative; flex: 0 0 72mm; } .pic img { width: 72mm; border: 0.4pt solid #C8D0D5; display: block; }
.n { position: absolute; right: 1.5mm; bottom: 1.5mm; background: #0F1B2D; color: #fff; font-weight: bold;
     font-size: 9pt; padding: 0.5mm 1.8mm; border-radius: 2mm; }
.txt { flex: 1; } .say { margin: 1.5mm 0 1.5mm 0; line-height: 1.38; }
.ex { color: #6B7A90; font-size: 8.6pt; margin: 0.8mm 0; line-height: 1.3; }
.badges { display: flex; flex-wrap: wrap; gap: 1.2mm; }
.b { font-size: 8pt; border: 0.4pt solid #C3CBD8; border-radius: 3mm; padding: 0.2mm 2mm; color: #52627A; }
.b.dur { background: #0F1B2D; color: #fff; border-color: #0F1B2D; font-weight: bold; }
.b.morph { background: #E7F4F6; color: #0B7A8C; border-color: #9ED3DB; font-weight: bold; }
.click { background: #0E8FA3; color: #fff; font-size: 7.5pt; font-weight: bold; padding: 0.1mm 1.4mm;
         border-radius: 1.5mm; letter-spacing: 0.3pt; }
.pause { background: #F2A33A; color: #fff; font-size: 7.5pt; font-weight: bold; padding: 0.1mm 1.4mm;
         border-radius: 1.5mm; }
.grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 4mm; } figure { margin: 0; }
figure img { width: 100%; border: 0.4pt solid #C8D0D5; } figcaption { font-size: 8.5pt; color: #52627A; }
.box { background: #F1F4F9; border-radius: 2mm; padding: 3mm 4mm; margin: 0 0 5mm 0; line-height: 1.4; }
.pb { break-before: page; }
"""
doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>TORS'26 rehearsal script</title>
<style>{css}</style></head><body>
<h1>TORS’26 · rehearsal script</h1>
<p class="sub">Context-Dependent Selection of Urban Routing Policies · Mohamed Yassine Neifar, Ahmed Frikha, Nadir Farhi
</p>
<div class="box"><b>Plan: {end} including Thank you</b> (slot 15:00) · {words} spoken words · 24 talk slides ·
{n_clicks} clicks ·
{n_morph} Morph transitions (manual advance throughout).<br>
<span class="click">CLICK</span> = advance once · <span class="pause">PAUSE</span> = stop for about two seconds ·
<span class="b morph">Morph from NN</span> = the slide arrives by Morph, nothing to do.<br>
Backups A1–A6 (slides 25–30) are hidden: advancing past Thank you ends the show. Open them with the A buttons on the
Thank-you slide; ‘← Thank you’ returns. Any slide: type its number, then Enter.</div>
{"".join(blocks)}
<div class="pb"></div><h2>Hidden backups (open from the Thank-you slide)</h2><div class="grid">{backs}</div>
</body></html>"""
hp = os.path.join(work, "index.html")
open(hp, "w").write(doc)
js = os.path.join(work, "print.js")
open(js, "w").write(
    "const { chromium } = require('playwright');\n(async () => {\n const b = await chromium.launch();\n"
    " const p = await b.newPage();\n"
    f" await p.goto('file://{hp}', {{ waitUntil: 'load' }});\n"
    f" await p.pdf({{ path: '{os.path.abspath(out)}', format: 'A4', printBackground: true, displayHeaderFooter: true,"
    " headerTemplate: '<span></span>', footerTemplate: '<div style=\"font-size:7pt;color:#8592A6;width:100%;"
    "text-align:center\">TORS’26 rehearsal script · <span class=\"pageNumber\"></span> / <span class=\"totalPages\">"
    "</span></div>', margin: { top: '12mm', bottom: '14mm', left: '12mm', right: '12mm' } });\n"
    " await b.close();\n})();\n")
subprocess.run(["node", js], check=True)
print("saved", out)
