"""Render every click state of the animated slides: state k = what the audience sees after k clicks
(an auto-start group plays before state 0). Entrance effects only; motion paths are left in place.
    python3 scripts/states.py deck.pptx outdir [slides]"""
import os, re, shutil, subprocess, sys, zipfile
from lxml import etree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rlib

SK = "/root/.claude/skills/synced/7948ecce-7287-4ca6-b53c-63819196b296_e8c7c931-f631-4197-9da5-a88b3ef18e10/pptx"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def groups(sld):
    t = sld.find(P + "timing")
    if t is None:
        return []
    main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"]
    if not main:
        return []
    out = []
    for par in main[0].find(P + "childTnLst"):
        auto = any(c.get("evt") == "onBegin" for c in par.find(P + "cTn").find(P + "stCondLst"))
        ids, ex = [], []
        for c in par.iter(P + "cTn"):
            if c.get("presetClass") == "entr":
                ids += [x.get("spid") for x in c.iter(P + "spTgt")]
            if c.get("presetClass") == "exit":
                ex += [x.get("spid") for x in c.iter(P + "spTgt")]
        out.append((auto, ids, ex))
    return out


def moves(sld):
    """Per click group: (spid, motion path) of every motion-path effect."""
    t = sld.find(P + "timing")
    main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"]
    return [[(c.find(".//" + P + "spTgt").get("spid"), c.find(".//" + P + "animMotion").get("path"))
             for c in par.iter(P + "cTn") if c.get("presetClass") == "path"] for par in main[0].find(P + "childTnLst")]


MV = {}


def main(deck, outdir, sel=None):
    work = os.path.join(outdir, "unz")
    shutil.rmtree(outdir, ignore_errors=True)
    os.makedirs(work)
    zipfile.ZipFile(deck).extractall(work)
    pres = open(os.path.join(work, "ppt", "presentation.xml")).read()
    rels = open(os.path.join(work, "ppt", "_rels", "presentation.xml.rels")).read()
    order = re.findall(r'<p:sldId id="\d+" r:id="(rId\d+)"/>', pres)
    tgt = {m.group(1): m.group(2) for m in re.finditer(r'Id="(rId\d+)"[^>]*Target="slides/(slide\d+\.xml)"', rels)}
    tgt.update({m.group(2): m.group(1) for m in re.finditer(r'Target="slides/(slide\d+\.xml)"[^>]*Id="(rId\d+)"', rels)})
    files = [tgt[r] for r in order]
    plan = []
    for n, f in enumerate(files, 1):
        if sel and n not in sel:
            continue
        sld = etree.parse(os.path.join(work, "ppt", "slides", f)).getroot()
        gs = groups(sld)
        n_click = sum(1 for a, *_ in gs if not a)
        if not gs:
            continue
        plan.append((n, f, gs, n_click, moves(sld)))
    made, labels = [], []
    for n, f, gs, nc, mv in plan:
        for k in range(nc + 1):
            res = subprocess.run([sys.executable, os.path.join(SK, "scripts", "add_slide.py"), work, f],
                                 capture_output=True, text=True, check=True).stdout
            new = re.search(r"Created ppt/slides/(slide\d+\.xml)", res).group(1)
            made.append((new, gs, k))
            MV[new] = mv
            labels.append(f"{n:02d}·{k}")
    # keep only the state slides, in order
    pres = open(os.path.join(work, "ppt", "presentation.xml")).read()
    rels = open(os.path.join(work, "ppt", "_rels", "presentation.xml.rels")).read()
    rid = {m.group(2): m.group(1) for m in re.finditer(r'Id="(rId\d+)"[^>]*Target="slides/(slide\d+\.xml)"', rels)}
    ids = dict(re.findall(r'<p:sldId id="(\d+)" r:id="(rId\d+)"/>', pres))
    byrid = {v: k for k, v in ids.items()}
    lst = "".join(f'<p:sldId id="{byrid[rid[f]]}" r:id="{rid[f]}"/>' for f, _, _ in made)
    pres = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", f"<p:sldIdLst>{lst}</p:sldIdLst>", pres, flags=re.S)
    pres = re.sub(r"<p:custShowLst>.*?</p:custShowLst>", "", pres, flags=re.S)
    pres = re.sub(r"<p:extLst>.*?</p:extLst>", "", pres, flags=re.S)
    open(os.path.join(work, "ppt", "presentation.xml"), "w").write(pres)
    for f, gs, k in made:
        path = os.path.join(work, "ppt", "slides", f)
        sld = etree.parse(path)
        root = sld.getroot()
        shown, hidden, gone, clicks, moved = set(), set(), set(), 0, {}
        for gi, (auto, sp, ex) in enumerate(gs):
            if not auto:
                clicks += 1
            (shown if clicks <= k else hidden).update(sp)
            if clicks <= k:
                gone.update(ex)
                for spid, mpath in MV[f][gi]:
                    nums = [float(v) for v in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", mpath)]
                    moved[spid] = (nums[-2] * 12192000, nums[-1] * 6858000)
        for el in list(root.iter()):
            if el.tag.endswith("}cNvPr") and el.get("id") in moved:
                off = el.getparent().getparent().find(".//{http://schemas.openxmlformats.org/drawingml/2006/main}off")
                off.set("x", str(int(int(off.get("x")) + moved[el.get("id")][0])))
                off.set("y", str(int(int(off.get("y")) + moved[el.get("id")][1])))
        hidden = (hidden - shown) | gone
        for el in list(root.iter()):
            if el.tag.endswith("}cNvPr") and el.get("id") in hidden:
                shp = el.getparent().getparent()
                shp.getparent().remove(shp)
        t = root.find(P + "timing")
        if t is not None:
            root.remove(t)
        sld.write(path, xml_declaration=True, encoding="UTF-8", standalone=True)
    out = os.path.join(outdir, "states.pptx")
    subprocess.run(f"cd {work} && zip -qXrDy {os.path.abspath(out)} .", shell=True, check=True)
    pdf = rlib.to_pdf(out, outdir)
    pngs = rlib.to_png(pdf, os.path.join(outdir, "st"), 80)
    return pngs, labels


if __name__ == "__main__":
    sel = {int(x) for x in sys.argv[3].split(",")} if len(sys.argv) > 3 else None
    pngs, labels = main(sys.argv[1], sys.argv[2], sel)
    by = {}
    for p, l in zip(pngs, labels):
        by.setdefault(l.split("·")[0], []).append((p, l))
    for sl, items in by.items():
        rlib.sheet([p for p, _ in items], os.path.join(sys.argv[2], f"sheet_{sl}.png"), cols=min(len(items), 3),
                   labels=[l for _, l in items], width=640)
    print(len(pngs), "states;", ", ".join(f"{k}:{len(v)}" for k, v in by.items()))
