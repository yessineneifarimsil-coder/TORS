"""Package-level QA for the animated deck (run from presentation_TORS26/source).
Checks: slide count, unique shape IDs and Morph names per slide, timing targets, build list, click counts vs
script cues, transitions, internal links, custom shows, sections, notes, motion-path end positions, and a
LibreOffice round trip (pptx -> odp) to see whether animations and transitions survive import."""
import json, os, re, subprocess, sys, zipfile
from lxml import etree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from notes import FULL, SHORT
from scenes import LABELS, SHORT as SHORT_LABELS

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
RELNS = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "p14": P14, "p159": P159}
EMU_W, EMU_H = 12192000, 6858000

deck = os.path.join(ROOT, "build", "TORS26_Conference_Animated.pptx")
z = zipfile.ZipFile(deck)
X = lambda n: etree.fromstring(z.read(n))
pres = X("ppt/presentation.xml")
prels = {r.get("Id"): r.get("Target") for r in X("ppt/_rels/presentation.xml.rels")}
sld_ids = pres.findall("p:sldIdLst/p:sldId", NS)
slide_files = ["ppt/" + prels[s.get(f"{{{R}}}id")] for s in sld_ids]
id_to_label = {s.get("id"): LABELS[i] for i, s in enumerate(sld_ids)}
file_to_label = {f: LABELS[i] for i, f in enumerate(slide_files)}
problems, report = [], {"slides": {}}


def fail(msg):
    problems.append(msg)


if len(slide_files) != 30:
    fail(f"slide count {len(slide_files)} != 30")
prev_names = None
total_main_clicks = 0
for i, f in enumerate(slide_files):
    lb = LABELS[i]
    s = X(f)
    rels = {r.get("Id"): r.get("Target") for r in X(f.replace("slides/", "slides/_rels/") + ".rels")}
    ids = [c.get("id") for c in s.iter(f"{{{P}}}cNvPr")]
    dup = sorted({x for x in ids if ids.count(x) > 1})
    if dup:
        fail(f"{lb}: duplicate shape ids {dup}")
    names = [c.get("name") for c in s.iter(f"{{{P}}}cNvPr")]
    mnames = [n for n in names if n.startswith("!!")]
    if len(mnames) != len(set(mnames)):
        fail(f"{lb}: duplicate !! names")
    tg = [t.get("spid") for t in s.iter(f"{{{P}}}spTgt")]
    missing = sorted(set(tg) - set(ids))
    if missing:
        fail(f"{lb}: timing targets missing {missing}")
    bld = [b.get("spid") for b in s.iter(f"{{{P}}}bldP")]
    if set(bld) - set(ids):
        fail(f"{lb}: bldP targets missing")
    clicks = len([c for c in s.iter(f"{{{P}}}cond") if c.get("delay") == "indefinite"])
    effects = len(tg)
    cues = len(re.findall(r"\[CLICK (\d+)\]", FULL.get(lb, "")))
    if lb in FULL and cues != clicks:
        fail(f"{lb}: script has {cues} click cues, slide has {clicks} clicks")
    if lb in SHORT and len(re.findall(r"\[CLICK", SHORT[lb])) != clicks:
        fail(f"{lb}: short script click cues differ from slide clicks")
    if lb.startswith("s"):
        total_main_clicks += clicks
    if lb.startswith("A") and clicks:
        fail(f"{lb}: backup slide has animations")
    if any(c.get("delay") not in ("indefinite", None) and c.get("evt") == "onBegin" for c in s.iter(f"{{{P}}}cond")):
        fail(f"{lb}: after-previous / auto timing present")
    tr = s.find(".//p:transition", NS)
    adv = tr.get("advTm") if tr is not None else None
    if adv:
        fail(f"{lb}: auto-advance set")
    kind = "morph" if s.find(".//p159:morph", NS) is not None else ("fade" if tr is not None else "none")
    dur = None
    for t in s.iter(f"{{{P}}}transition"):
        dur = t.get(f"{{{P14}}}dur") or dur
    # motion paths: end position inside the slide
    off = {c.get("id"): None for c in s.iter(f"{{{P}}}cNvPr")}
    for sp in s.iter():
        nv = sp.find("./*/p:cNvPr", NS)
        xf = sp.find("./p:spPr/a:xfrm", NS)
        if nv is not None and xf is not None and xf.find("a:off", NS) is not None:
            o, e = xf.find("a:off", NS), xf.find("a:ext", NS)
            off[nv.get("id")] = (int(o.get("x")), int(o.get("y")), int(e.get("cx")), int(e.get("cy")))
    for m in s.iter(f"{{{P}}}animMotion"):
        sid = m.find(".//p:spTgt", NS).get("spid")
        dx, dy = [float(v) for v in m.get("path").split()[4:6]]
        x, y, w, h = off[sid]
        x2, y2 = x + dx * EMU_W, y + dy * EMU_H
        if x2 < 0 or y2 < 0 or x2 + w > EMU_W or y2 + h > EMU_H:
            fail(f"{lb}: motion of shape {sid} ends outside the slide")
    # links
    links = []
    for h in s.iter(f"{{{A}}}hlinkClick"):
        rid = h.get(f"{{{R}}}id")
        tgt = rels.get(rid)
        if h.get("action") != "ppaction://hlinksldjump" or not tgt:
            fail(f"{lb}: bad hyperlink {rid}")
            continue
        tf = os.path.normpath(os.path.join("ppt/slides", tgt))
        if tf not in file_to_label:
            fail(f"{lb}: link to missing slide {tgt}")
        else:
            links.append(file_to_label[tf])
    # morph pairing with the previous slide
    morph = None
    if kind == "morph" and prev_names is not None:
        cur = set(mnames)
        anim_ids = set(tg)
        risky = [c.get("name") for c in s.iter(f"{{{P}}}cNvPr")
                 if c.get("name") in prev_names and c.get("id") in anim_ids]
        if risky:
            fail(f"{lb}: Morph-matched names carry entrance effects: {risky[:5]}")
        morph = dict(matched=len(cur & prev_names), only_previous=len(prev_names - cur), only_this=len(cur - prev_names))
    prev_names = set(mnames)
    has_notes = any("notesSlide" in t for t in rels.values())
    if not has_notes:
        fail(f"{lb}: no speaker notes")
    report["slides"][lb] = dict(file=f, shapes=len(ids), clicks=clicks, effects=effects, transition=kind,
                                transition_ms=dur, links=links, morph=morph)
report["main_talk_clicks"] = total_main_clicks
if not 25 <= total_main_clicks <= 35:
    fail(f"main-talk clicks {total_main_clicks} outside 25-35")
# custom shows
shows = {}
for cs in pres.iter(f"{{{P}}}custShow"):
    labs = []
    for e in cs.iter(f"{{{P}}}sld"):
        t = prels.get(e.get(f"{{{R}}}id"))
        labs.append(file_to_label.get("ppt/" + t, "MISSING") if t else "MISSING")
    shows[cs.get("name")] = labs
    if "MISSING" in labs:
        fail(f"custom show {cs.get('name')} has unresolved slides")
report["custom_shows"] = shows
if shows.get("Short route 7:30") != SHORT_LABELS:
    fail("short custom show does not match the planned slide list")
if shows.get("Full talk 11:00") != LABELS[:24]:
    fail("full custom show does not list slides 01-24")
# sections
secs = {}
for sec in pres.iter(f"{{{P14}}}section"):
    secs[sec.get("name")] = [id_to_label.get(e.get("id"), "MISSING") for e in sec.iter(f"{{{P14}}}sldId")]
flat = [x for v in secs.values() for x in v]
if sorted(flat) != sorted(LABELS):
    fail("sections do not cover every slide exactly once")
report["sections"] = secs
# backup reachability: every A-slide is linked from a talk slide and links back
inbound = {a: [lb for lb, d in report["slides"].items() if a in d["links"] and lb.startswith("s")] for a in LABELS[24:]}
for a, src in inbound.items():
    if not src:
        fail(f"{a}: not linked from any talk slide")
    if not any(t.startswith("s") for t in report["slides"][a]["links"]):
        fail(f"{a}: no return link")
report["backup_inbound"] = inbound

# LibreOffice round trip
out = os.path.join(ROOT, "build", "qa")
os.makedirs(out, exist_ok=True)
soff = os.environ.get("SOFFICE_PY", "/root/.claude/skills/synced/7948ecce-7287-4ca6-b53c-63819196b296_"
                      "e8c7c931-f631-4197-9da5-a88b3ef18e10/pptx/scripts/office/soffice.py")
try:
    subprocess.run([sys.executable, soff, "--headless", "--convert-to", "odp", "--outdir", out, deck], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    oz = zipfile.ZipFile(os.path.join(out, "TORS26_Conference_Animated.odp"))
    c = oz.read("content.xml").decode("utf8")
    st = oz.read("styles.xml").decode("utf8") + c
    report["libreoffice_roundtrip"] = dict(
        on_click_groups=c.count('presentation:node-type="on-click"'),
        entrance_effects=c.count('presentation:preset-class="entrance"'),
        motion_paths=c.count("anim:animateMotion"),
        transitions=len(re.findall(r'transition-type|smil:type="(fade|barWipe)', st)),
        pages=c.count("<draw:page "))
except Exception as e:  # noqa
    report["libreoffice_roundtrip"] = f"failed: {e}"

report["problems"] = problems
json.dump(report, open(os.path.join(out, "package_qa.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in report.items() if k != "slides"}, indent=1)[:3000])
print("PROBLEMS:", len(problems))
for p in problems:
    print(" -", p)
