"""Package checks: slide count, Morph pairs (unique !! names), animation targets, click counts vs notes, custom show."""
import re, sys, zipfile
from collections import Counter
from pptx import Presentation
sys.path.insert(0, 'scripts')
from states import groups
f = sys.argv[1]
prs = Presentation(f)
SL = list(prs.slides)
print("slides", len(SL))
names = []
for s in SL:
    ns = []
    for sh in s.shapes:
        ns.append(sh.name)
        if sh.shape_type == 6:
            ns += [x.name for x in sh.shapes]
    names.append(ns)
bad = 0
EFFECTS = [0]
CLICKS = [0]
PAIRS = []
for i, s in enumerate(SL, 1):
    x = s._element.xml
    morph = "p159:morph" in x
    bang = Counter(n for n in names[i - 1] if n.startswith("!!"))
    dup = [n for n, c in bang.items() if c > 1]
    if dup:
        print(f"  slide {i}: DUPLICATE !! names {dup}"); bad += 1
    if morph and i > 1:
        PAIRS.append(f"{i-1:02d}->{i:02d}")
        prev = {n for n in names[i - 2] if n.startswith("!!")}
        cur = set(bang)
        print(f"  morph {i-1:02d}->{i:02d}: matched {len(prev & cur)} {sorted(prev & cur)[:8]}  only-prev {len(prev - cur)}  only-new {len(cur - prev)}")
        # arrival objects must be visible when the slide starts; departure objects must still be visible at the end
        byname = lambda sl: {sh.name: sh.shape_id for sh in sl.shapes}
        g_new, g_old = groups(s._element), groups(SL[i - 2]._element)
        entr_new = {x for _, e, _ in g_new for x in e}
        exit_old = {x for _, _, ex in g_old for x in ex}
        bn, bo = byname(s), byname(SL[i - 2])
        for n in prev & cur:
            if str(bn[n]) in entr_new:
                print(f"    ! {n} is hidden on arrival (entrance effect on slide {i})"); bad += 1
            if str(bo[n]) in exit_old:
                print(f"    ! {n} has left slide {i-1} before the transition"); bad += 1
    ids = {sh.shape_id for sh in s.shapes}
    for g in s.shapes:
        if g.shape_type == 6:
            ids |= {x.shape_id for x in g.shapes}
    sp = {int(v) for v in re.findall(r'spid="(\d+)"', x)}
    if not sp <= ids:
        print(f"  slide {i}: missing animation targets {sp - ids}"); bad += 1
    multi = [c for c in s._element.iter("{http://schemas.openxmlformats.org/presentationml/2006/main}cTn")
             if len(c.findall("{http://schemas.openxmlformats.org/presentationml/2006/main}childTnLst")) > 1]
    if multi:
        print(f"  slide {i}: {len(multi)} timing nodes with several childTnLst"); bad += 1
    ct = re.findall(r'<p:cTn id="(\d+)"', x)
    if len(ct) != len(set(ct)):
        print(f"  slide {i}: duplicate cTn ids"); bad += 1
    # repeated entrances of one object inside one click group
    tm = s._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}timing")
    if tm is not None:
        Pn = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
        mains = [c for c in tm.iter(Pn + "cTn") if c.get("nodeType") == "mainSeq"]
        for k, g in enumerate(mains[0].find(Pn + "childTnLst") if mains else [], 1):
            ent = [x.find(".//" + Pn + "spTgt").get("spid") for x in g.iter(Pn + "cTn") if x.get("presetClass") == "entr"]
            if len(ent) != len(set(ent)):
                print(f"  slide {i} click {k}: {len(ent)} entrances for {len(set(ent))} objects"); bad += 1
            EFFECTS[0] += sum(1 for x in g.iter(Pn + "cTn") if x.get("presetClass"))
    gs = groups(s._element)
    nclick = sum(1 for a, *_ in gs if not a)
    auto = sum(1 for a, *_ in gs if a)
    h = s.notes_slide.notes_text_frame.text.split("\n")[0]
    mh = re.search(r"clicks: (\d+)", h)
    if mh is None:                       # backups: no timing header
        print(f"  {i:02d} clicks={nclick} (backup) notes-header: {h[:60]}")
        continue
    nc = int(mh.group(1))
    adv = 'advTm' in x
    CLICKS[0] += nclick
    flag = "" if nc == nclick else "  <-- MISMATCH"
    if flag: bad += 1
    print(f"  {i:02d} clicks={nclick} auto={auto} notes={nc} advTm={adv} morph={morph}{flag}")
z = zipfile.ZipFile(f)
for part in z.namelist():                         # official spelling only
    if part.endswith(".xml") and re.search(r"Yessine|Naifar", z.read(part).decode("utf8", "ignore")):
        print("  old name spelling in", part); bad += 1
hidden = [i for i, s in enumerate(SL, 1) if s._element.get("show") == "0"]
print("hidden slides", hidden)
if len(SL) == 30:                                 # zoom navigation: Thank you <-> backups (non-sequential Morph)
    for k in range(6):
        nm = f"!!ZoomA{k + 1}"
        both = {n for n in names[23] if n.startswith("!!")} & {n for n in names[24 + k] if n.startswith("!!")}
        tl = [SL[j]._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}timing") for j in (23, 24 + k)]
        static = all(t is None or not list(t.iter("{http://schemas.openxmlformats.org/presentationml/2006/main}spTgt"))
                     for t in tl)
        ok = both == {nm} and static and "p159:morph" in SL[24 + k]._element.xml and "p159:morph" in SL[23]._element.xml
        print(f"  zoom 24<->{25 + k}: matched {sorted(both)} static={static} ok={ok}")
        bad += not ok
p = z.read("ppt/presentation.xml").decode()
print("custom shows", re.findall(r'custShow name="([^"]+)"', p), "slides in show", len(re.findall(r"<p:sld r:id", p)))
print("sections", re.findall(r'section name="([^"]+)"', p))
print("morph pairs", len(PAIRS), PAIRS)
print("speaker clicks", CLICKS[0], "| individual effects", EFFECTS[0])
print("problems", bad)
