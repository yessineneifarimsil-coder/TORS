"""Render every slide, hidden backups included (LibreOffice skips hidden slides in PDF export).
    python3 scripts/render_all.py deck.pptx outdir [dpi]"""
import os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rlib

deck, out = sys.argv[1], sys.argv[2]
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 80
os.makedirs(out, exist_ok=True)
tmp = os.path.join(out, "all_" + os.path.basename(deck))
with zipfile.ZipFile(deck) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for it in zin.infolist():
        data = zin.read(it.filename)
        if re.fullmatch(r"ppt/slides/slide\d+\.xml", it.filename):
            data = re.sub(rb'(<p:sld\b[^>]*?) show="0"', rb"\1", data, count=1)
        zout.writestr(it, data)
pdf = rlib.to_pdf(tmp, out)
p = rlib.to_png(pdf, os.path.join(out, "s"), dpi)
for k in range(0, len(p), 12):
    rlib.sheet(p[k:k + 12], os.path.join(out, f"sheet{k // 12 + 1}.jpg"), cols=3,
               labels=[f"{i + 1:02d}" for i in range(k, min(k + 12, len(p)))], width=640)
print(len(p), "slides rendered")
