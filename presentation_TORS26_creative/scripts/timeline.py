"""Print an animation timeline per slide: click groups -> effects (node type, preset, filter, delay, dur, target)."""
import sys, re
from pptx import Presentation
from lxml import etree
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
PRESET = {1: "appear", 10: "fade", 22: "wipe", 23: "zoom", 53: "fadezoom", 2: "flyin", 8: "spin", 42: "ascend", 47: "descend", 16: "split", 21: "wheel", 17: "stretch", 26: "bounce", 31: "grow&turn", 6: "growshrink", 0: "custom"}
def timeline(slide):
    names = {sh.shape_id: sh.name for sh in slide.shapes}
    for g in slide.shapes:
        if g.shape_type == 6:
            for s in g.shapes: names[s.shape_id] = s.name
    t = slide._element.find(P + "timing")
    out = []
    if t is None: return out
    main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"]
    if not main: return out
    for clickpar in main[0].find(P + "childTnLst"):
        steps = []
        for c in clickpar.iter(P + "cTn"):
            if c.get("presetClass"):
                tg = c.find(".//" + P + "spTgt")
                filt = c.find(".//" + P + "animEffect")
                d = c.find(P + "stCondLst/" + P + "cond")
                dur = [x.get("dur") for x in c.iter(P + "cTn") if x.get("dur") and x.get("dur") != "1"]
                steps.append((c.get("nodeType"), c.get("presetClass"), PRESET.get(int(c.get("presetID", 0)), c.get("presetID")),
                              filt.get("filter") if filt is not None else "", d.get("delay") if d is not None else "",
                              dur[0] if dur else "", names.get(int(tg.get("spid")), tg.get("spid")) if tg is not None else "?"))
        out.append(steps)
    return out
if __name__ == "__main__":
    prs = Presentation(sys.argv[1])
    sel = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(1, len(prs.slides) + 1)
    for i in sel:
        s = prs.slides[i - 1]
        x = s._element.xml
        m = re.search(r"<p:transition.*?</p:transition>|<mc:AlternateContent.*?</mc:AlternateContent>", x, re.S)
        tr = re.findall(r"<(p159:morph|p:fade|p:push|p:wipe|p14:\w+|p:cut)", m.group(0)) if m else []
        ac = 'advClick="0"' not in x
        print(f"== slide {i}  transition={tr}  advClick={ac} advTm={'advTm' in x}")
        for k, steps in enumerate(timeline(s)):
            trig = steps[0][0] if steps else ""
            print(f"  group {k+1} [{trig}] " + "; ".join(f"{a[0][:4]}/{a[1]}/{a[2]}{'('+a[3]+')' if a[3] else ''} d{a[4]} t{a[5]} {a[6]}" for a in steps)[:900])
