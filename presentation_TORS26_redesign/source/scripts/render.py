"""Render build outputs with LibreOffice (PDF) and pdftoppm (PNG), then make contact sheets.
  python3 scripts/render.py [dpi]          (run from presentation_TORS26/source)
Needs the pptx skill's soffice wrapper (bare soffice hangs in this sandbox); path via $SOFFICE_PY."""
import glob, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "build")
R = os.path.join(B, "render")
SOFF = os.environ.get("SOFFICE_PY", "/root/.claude/skills/synced/7948ecce-7287-4ca6-b53c-63819196b296_"
                      "e8c7c931-f631-4197-9da5-a88b3ef18e10/pptx/scripts/office/soffice.py")
DPI = int(sys.argv[1]) if len(sys.argv) > 1 else 110
LABELS = [f"{i:02d}" for i in range(1, 24)] + [f"A{i}" for i in range(1, 7)] + ["24"]   # physical order


def to_pdf(pptx, outdir):
    os.makedirs(outdir, exist_ok=True)
    subprocess.run([sys.executable, SOFF, "--headless", "--convert-to", "pdf", "--outdir", outdir, pptx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    return os.path.join(outdir, os.path.splitext(os.path.basename(pptx))[0] + ".pdf")


def to_png(pdf, prefix, dpi):
    for f in glob.glob(prefix + "-*.png"):
        os.remove(f)
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", pdf, prefix], check=True)
    return sorted(glob.glob(prefix + "-*.png"))


def sheet(files, out, cols=5, labels=None, width=520):
    ims = [Image.open(f).convert("RGB") for f in files]
    ims = [im.resize((width, int(im.height * width / im.width))) for im in ims]
    w, h = ims[0].size
    pad, lab = 10, 26
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w + (cols + 1) * pad, rows * (h + lab) + (rows + 1) * pad), "white")
    d = ImageDraw.Draw(S)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
    except OSError:
        font = None
    for i, im in enumerate(ims):
        x, y = pad + (i % cols) * (w + pad), pad + (i // cols) * (h + lab + pad)
        S.paste(im, (x, y + lab))
        d.rectangle([x, y + lab, x + w - 1, y + lab + h - 1], outline="#C8D0D5")
        if labels:
            d.text((x, y + 4), labels[i], fill="#12283A", font=font)
    S.save(out, quality=90)


if __name__ == "__main__":
    os.makedirs(R, exist_ok=True)
    pdf = to_pdf(os.path.join(B, "TORS26_Final_States.pptx"), R)
    pngs = to_png(pdf, os.path.join(R, "slide"), DPI)
    sheet(pngs, os.path.join(B, "contact_sheet_final_states.jpg"), cols=5,
          labels=[f"{l}  final state" for l in LABELS])
    pngs_small = to_png(pdf, os.path.join(R, "small"), 60)
    st = os.path.join(B, "states")
    import json
    seqs = json.load(open(os.path.join(st, "sequences.json")))
    def lab(lb, step):
        if ">" in lb:
            return f"{lb}  morph t={step:.2f}"
        lb = lb.lstrip("s")
        return f"{lb}  initial" if step == 0 else f"{lb}  after click {step}"
    for f in sorted(glob.glob(os.path.join(st, "*.pptx"))):
        k = os.path.splitext(os.path.basename(f))[0]
        p = to_pdf(f, os.path.join(R, "states"))
        imgs = to_png(p, os.path.join(R, "states", k), 80)
        sheet(imgs, os.path.join(B, f"storyboard_{k}.jpg"), cols=(min(len(imgs), 5) if k != "all_initial" else 6),
              labels=[lab(a, b) for a, b in seqs[k]])
    print("rendered", len(pngs), "final-state slides")
