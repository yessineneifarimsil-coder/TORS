"""Package QA for the redesigned deck (run from presentation_TORS26_redesign/source).
Checks the physical order, hidden annexes, numbering, cover/outline/closing requirements, unique IDs and Morph names,
timing and build targets, click counts vs script cues, internal links (incl. 'last slide viewed' returns), custom
shows and the predecessor of every Morph slide in both shows, sections, notes, motion end positions, and a
LibreOffice import (pptx -> odp)."""
import json, os, re, subprocess, sys, zipfile
from lxml import etree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from notes import FULL, SHORT
from scenes import PHYS, TALK, ANNEX, SHORT as SHORT_LABELS

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
NS = {"p": P, "a": A, "r": R, "p14": P14, "p159": P159}
EMU_W, EMU_H = 12192000, 6858000
deck = os.path.join(ROOT, "build", "TORS26_Conference_Redesigned.pptx")
z = zipfile.ZipFile(deck)
X = lambda n: etree.fromstring(z.read(n))
pres = X("ppt/presentation.xml")
prels = {r.get("Id"): r.get("Target") for r in X("ppt/_rels/presentation.xml.rels")}
sld_ids = pres.findall("p:sldIdLst/p:sldId", NS)
files = ["ppt/" + prels[s.get(f"{{{R}}}id")] for s in sld_ids]
f2l = {f: PHYS[i] for i, f in enumerate(files)}
id2l = {s.get("id"): PHYS[i] for i, s in enumerate(sld_ids)}
problems, rep = [], {"slides": {}}
fail = problems.append


def texts(el):
    return ["".join(t.text or "" for t in p.iter(f"{{{A}}}t")) for p in el.iter(f"{{{A}}}p")]


if len(files) != 30:
    fail(f"slide count {len(files)}")
names_by = {}
total = {"full": 0}
for i, f in enumerate(files):
    lb = PHYS[i]
    s = X(f)
    rels = {r.get("Id"): r.get("Target") for r in X(f.replace("slides/", "slides/_rels/") + ".rels")}
    hidden = s.get("show") == "0"
    if (lb in ANNEX) != hidden:
        fail(f"{lb}: hidden={hidden}")
    ids = [c.get("id") for c in s.iter(f"{{{P}}}cNvPr")]
    if len(ids) != len(set(ids)):
        fail(f"{lb}: duplicate shape ids")
    nm = {c.get("id"): c.get("name") for c in s.iter(f"{{{P}}}cNvPr")}
    m = [n for n in nm.values() if n.startswith("!!")]
    if len(m) != len(set(m)):
        fail(f"{lb}: duplicate !! names")
    names_by[lb] = set(m)
    tg = [t.get("spid") for t in s.iter(f"{{{P}}}spTgt")]
    if set(tg) - set(ids):
        fail(f"{lb}: timing targets missing")
    if {b.get("spid") for b in s.iter(f"{{{P}}}bldP")} - set(ids):
        fail(f"{lb}: build targets missing")
    tn = [int(c.get("id")) for c in s.iter(f"{{{P}}}cTn")]
    if len(tn) != len(set(tn)):
        fail(f"{lb}: duplicate animation node ids")
    clicks = len([c for c in s.iter(f"{{{P}}}cond") if c.get("delay") == "indefinite"])
    if lb in TALK:
        total["full"] += clicks
        if len(re.findall(r"\[CLICK", FULL[lb])) != clicks:
            fail(f"{lb}: full script cues != {clicks} clicks")
        if lb in SHORT and len(re.findall(r"\[CLICK", SHORT[lb])) != clicks:
            fail(f"{lb}: short script cues != {clicks} clicks")
    elif clicks:
        fail(f"{lb}: annex has builds")
    tr = s.find(".//p:transition", NS)
    if tr is not None and tr.get("advTm"):
        fail(f"{lb}: auto-advance")
    kind = "morph" if s.find(".//p159:morph", NS) is not None else "fade"
    # number in the lower-right corner
    num = None
    for sp in s.iter(f"{{{P}}}sp"):
        if sp.find(".//p:cNvPr", NS).get("name") == "slide_number":
            off = sp.find(".//a:off", NS)
            num = ("".join(texts(sp)), int(off.get("x")) / 914400, int(off.get("y")) / 914400)
    want = lb if lb in ANNEX else f"{int(lb[1:]):02d} / 24"
    if not num or num[0] != want or num[1] < 11.5 or num[2] < 6.9:
        fail(f"{lb}: slide number missing or misplaced {num}")
    # motion end positions
    geo = {}
    for sp in s.iter():
        nv = sp.find("./*/p:cNvPr", NS)
        xf = sp.find("./p:spPr/a:xfrm", NS)
        if nv is not None and xf is not None and xf.find("a:off", NS) is not None:
            o, e = xf.find("a:off", NS), xf.find("a:ext", NS)
            geo[nv.get("id")] = (int(o.get("x")), int(o.get("y")), int(e.get("cx")), int(e.get("cy")))
    for mo in s.iter(f"{{{P}}}animMotion"):
        sid = mo.find(".//p:spTgt", NS).get("spid")
        dx, dy = [float(v) for v in mo.get("path").split()[4:6]]
        x, y, w, h = geo[sid]
        if x + dx * EMU_W < 0 or y + dy * EMU_H < 0 or x + dx * EMU_W + w > EMU_W or y + dy * EMU_H + h > EMU_H:
            fail(f"{lb}: motion ends outside the slide")
    links = []
    for h in s.iter(f"{{{A}}}hlinkClick"):
        act = h.get("action")
        if act == "ppaction://hlinkshowjump?jump=lastslideviewed":
            links.append("LAST"); continue
        tgt = rels.get(h.get(f"{{{R}}}id"))
        tf = os.path.normpath(os.path.join("ppt/slides", tgt)) if tgt else None
        if act != "ppaction://hlinksldjump" or tf not in f2l:
            fail(f"{lb}: bad link"); continue
        links.append(f2l[tf])
    if not any("notesSlide" in t for t in rels.values()):
        fail(f"{lb}: no notes")
    alltext = " ".join(texts(s))
    rep["slides"][lb] = dict(physical=i + 1, hidden=hidden, clicks=clicks, transition=kind, links=links,
                             number=num[0] if num else None)
    if lb == "s02" and "Outline" not in alltext:
        fail("s02: no Outline title")
    if lb == "s24" and "Thank you for your attention" not in alltext:
        fail("s24: thank-you text missing")
    if lb == "s01":
        pics = [p for p in s.iter(f"{{{P}}}pic")]
        title_y = [int(sp.find(".//a:off", NS).get("y")) for sp in s.iter(f"{{{P}}}sp")
                   if sp.find(".//p:cNvPr", NS).get("name") == "paper_title"][0]
        logo_bottom = max(int(p.find(".//a:off", NS).get("y")) + int(p.find(".//a:ext", NS).get("cy")) for p in pics)
        if len(pics) != 4 or logo_bottom >= title_y:
            fail("s01: logos not all above the title")
        rep["cover"] = dict(logos=len(pics), logo_bottom_in=round(logo_bottom / 914400, 2), title_top_in=round(title_y / 914400, 2))
if PHYS[-1] != "s24" or PHYS[23:29] != ANNEX:
    fail("physical order wrong")
rep["main_talk_clicks"] = total["full"]
if not 20 <= total["full"] <= 30:
    fail("click budget outside 20-30")
# annex navigation
for a in ANNEX:
    L_ = rep["slides"][a]["links"]
    if "LAST" not in L_ or "s24" not in L_:
        fail(f"{a}: missing back or closing link")
if not all(a in rep["slides"]["s24"]["links"] for a in ANNEX):
    fail("s24: A1-A6 index incomplete")
# custom shows and Morph predecessors
shows = {}
for cs in pres.iter(f"{{{P}}}custShow"):
    shows[cs.get("name")] = [f2l.get("ppt/" + prels.get(e.get(f"{{{R}}}id"), ""), "?") for e in cs.iter(f"{{{P}}}sld")]
rep["custom_shows"] = shows
if shows.get("Full talk 11:00") != TALK or shows.get("Short route 7:30") != SHORT_LABELS:
    fail("custom show lists differ from plan")
for nm_, lst in shows.items():
    if lst[-1] != "s24":
        fail(f"{nm_} does not end on 24")
pred = {}
normal = [lb for lb in PHYS if not rep["slides"][lb]["hidden"]]
for show, lst in list(shows.items()) + [("ordinary slideshow (hidden annexes skipped)", normal)]:
    for k, lb in enumerate(lst):
        if rep["slides"][lb]["transition"] == "morph" and k > 0:
            pr = lst[k - 1]
            matched = len(names_by[lb] & names_by[pr])
            pred.setdefault(lb, []).append(dict(show=show, predecessor=pr, matched_objects=matched))
            if matched == 0:
                fail(f"{lb}: Morph in '{show}' has no matched objects with predecessor {pr}")
rep["morph_predecessors"] = pred
# sections
secs = {sec.get("name"): [id2l.get(e.get("id")) for e in sec.iter(f"{{{P14}}}sldId")] for sec in pres.iter(f"{{{P14}}}section")}
if sorted(x for v in secs.values() for x in v) != sorted(PHYS):
    fail("sections incomplete")
rep["sections"] = secs
# LibreOffice import
def _hidden_pages(c):
    hid = set(re.findall(r'<style:style style:name="([^"]+)" style:family="drawing-page">(?:(?!</style:style>).)*'
                         r'presentation:visibility="hidden"', c, re.S))
    pages = re.findall(r'<draw:page draw:name="[^"]*" draw:style-name="([^"]+)"', c)
    return [i + 1 for i, st in enumerate(pages) if st in hid]


out = os.path.join(ROOT, "build", "qa"); os.makedirs(out, exist_ok=True)
soff = os.environ.get("SOFFICE_PY", "/root/.claude/skills/synced/7948ecce-7287-4ca6-b53c-63819196b296_"
                      "e8c7c931-f631-4197-9da5-a88b3ef18e10/pptx/scripts/office/soffice.py")
try:
    subprocess.run([sys.executable, soff, "--headless", "--convert-to", "odp", "--outdir", out, deck], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    c = zipfile.ZipFile(os.path.join(out, "TORS26_Conference_Redesigned.odp")).read("content.xml").decode("utf8")
    rep["libreoffice_import"] = dict(on_click_groups=c.count('presentation:node-type="on-click"'),
                                     motion_paths=c.count("anim:animateMotion"), pages=c.count("<draw:page "),
                                     hidden_pages=_hidden_pages(c))
except Exception as e:  # noqa
    rep["libreoffice_import"] = f"failed: {e}"
rep["problems"] = problems
json.dump(rep, open(os.path.join(out, "package_qa.json"), "w"), indent=1)
print(json.dumps({k: rep[k] for k in ("main_talk_clicks", "custom_shows", "morph_predecessors", "libreoffice_import",
                                      "cover")}, indent=0)[:2500])
print("PROBLEMS:", len(problems)); [print(" -", p) for p in problems]
