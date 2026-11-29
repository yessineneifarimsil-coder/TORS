"""Count entrance effects per click group (individual effects vs distinct objects) and list repeated entrances."""
import sys
from collections import Counter
from pptx import Presentation
from lxml import etree
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"


def report(f, slides):
    prs = Presentation(f)
    out = {}
    for n in slides:
        s = prs.slides[n - 1]
        names = {sh.shape_id: sh.name for sh in s.shapes}
        t = s._element.find(P + "timing")
        main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"][0].find(P + "childTnLst")
        for k, g in enumerate(main, 1):
            ent = [x.find(".//" + P + "spTgt").get("spid") for x in g.iter(P + "cTn") if x.get("presetClass") == "entr"]
            ex = sum(1 for x in g.iter(P + "cTn") if x.get("presetClass") == "exit")
            pa = sum(1 for x in g.iter(P + "cTn") if x.get("presetClass") == "path")
            c = Counter(ent)
            rep = {names.get(int(i), i): v for i, v in c.items() if v > 1}
            out[(n, k)] = (len(ent), len(c), ex, pa, rep)
            print(f"slide {n} click {k}: {len(ent)} entrance effects for {len(c)} objects; exits {ex}; paths {pa}; "
                  f"repeated: {dict(sorted(rep.items(), key=lambda x: -x[1])) or 'none'}")
    return out


if __name__ == "__main__":
    report(sys.argv[1], [int(x) for x in sys.argv[2].split(",")])
