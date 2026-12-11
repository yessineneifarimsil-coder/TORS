"""Shape, text and native-animation helpers for editing the TORS'26 deck in place (python-pptx + lxml)."""
import copy
from pptx.util import Emu
from pptx.oxml import parse_xml
from pptx.dml.color import RGBColor

E = 914400
NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
P, A = "{%s}" % NS["p"], "{%s}" % NS["a"]

NAVY, INK, GREY, LGREY, GRID = "12283A", "1D2B36", "5B6B75", "8A99A3", "D6D9D4"
TEAL, TEAL_L, AMBER, AMBER_D, AMBER_L = "1B7F79", "D6ECE9", "B87A12", "7E520A", "F6E9CE"
CORAL, CORAL_L, PANEL, BG, WHITE = "C2503A", "F7E1DC", "EDEEE9", "F7F6F1", "FFFFFF"
SPC, SP_L, TECOC, TECO_L, NAVTXT = "6D4C9F", "E7E1F0", "4F8A2B", "E3EEDA", "4F5D66"


# ------------------------------------------------------------------ lookup / text editing
def sh(slide, name):
    hits = [s for s in slide.shapes if s.name == name]
    assert len(hits) == 1, (name, len(hits))
    return hits[0]


def has(slide, name):
    return any(s.name == name for s in slide.shapes)


def set_paras(shape, texts):
    ps = shape.text_frame.paragraphs
    assert len(texts) == len(ps), (shape.name, len(ps), texts)
    for p, t in zip(ps, texts):
        runs = p.runs
        runs[0].text = t
        for r in runs[1:]:
            r._r.getparent().remove(r._r)


def set_size(shape, pt):
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Emu(int(pt * 12700))


def geom(shape, left=None, top=None, width=None, height=None):
    for k, v in (("left", left), ("top", top), ("width", width), ("height", height)):
        if v is not None:
            setattr(shape, k, Emu(round(v * E)))


def remove(shape):
    shape._element.getparent().remove(shape._element)


def rename(shape, name):
    shape._element.xpath("./*[1]/p:cNvPr")[0].set("name", name)


def next_id(slide):
    return max(int(x) for x in slide.shapes._spTree.xpath(".//p:cNvPr/@id")) + 1


# ------------------------------------------------------------------ new shapes
def _xfrm(x, y, w, h, rot=0, flipH=False, flipV=False):
    r = f' rot="{int(rot * 60000)}"' if rot else ""
    f = (' flipH="1"' if flipH else "") + (' flipV="1"' if flipV else "")
    return (f'<a:xfrm{r}{f}><a:off x="{round(x*E)}" y="{round(y*E)}"/>'
            f'<a:ext cx="{max(0, round(w*E))}" cy="{max(0, round(h*E))}"/></a:xfrm>')


def _fill(fill, alpha=None):
    if fill is None:
        return "<a:noFill/>"
    a = f'<a:alpha val="{int(alpha * 1000)}"/>' if alpha is not None else ""
    return f'<a:solidFill><a:srgbClr val="{fill}">{a}</a:srgbClr></a:solidFill>'


def _ln(color, w=12700, dash=None, cap=None, head=None, tail=None, alpha=None):
    if color is None:
        return "<a:ln><a:noFill/></a:ln>"
    d = f'<a:prstDash val="{dash}"/>' if dash else ""
    c = f' cap="{cap}"' if cap else ""
    a = f'<a:alpha val="{int(alpha * 1000)}"/>' if alpha is not None else ""
    he = f'<a:headEnd type="{head}" w="med" len="med"/>' if head else ""
    te = f'<a:tailEnd type="{tail}" w="med" len="med"/>' if tail else ""
    return (f'<a:ln w="{int(w)}"{c}><a:solidFill><a:srgbClr val="{color}">{a}</a:srgbClr></a:solidFill>'
            f'{d}<a:round/>{he}{te}</a:ln>')


def _run(t, sz, color, b=False, i=False, font="Calibri", baseline=None):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    bl = f' baseline="{baseline}"' if baseline else ""
    return (f'<a:r><a:rPr lang="en-GB" sz="{int(sz)}" b="{int(b)}" i="{int(i)}"{bl} dirty="0"><a:solidFill>'
            f'<a:srgbClr val="{color}"/></a:solidFill><a:latin typeface="{font}"/></a:rPr><a:t>{t}</a:t></a:r>')


def _add(slide, xml, before=None):
    el = parse_xml(f'<root xmlns:p="{NS["p"]}" xmlns:a="{NS["a"]}">{xml}</root>')[0]
    tree = slide.shapes._spTree
    if before is not None:
        before._element.addprevious(el)
    else:
        tree.append(el)
    for s in slide.shapes:
        if s._element is el:
            return s
    raise RuntimeError


def text(slide, name, x, y, w, h, paras, align="l", anchor="t", fill=None, line=None, prst="rect", lw=12700,
         dash=None, ins=0.0, tins=0.0, spc=92, adj=None, before=None, alpha=None):
    """paras: list of paragraphs; each a list of runs (text, size_pt, color[, bold[, italic]])."""
    sid = next_id(slide)
    av = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>' if adj is not None else "<a:avLst/>"
    body = ""
    for runs in paras:
        rr = "".join(_run(r[0], r[1] * 100, r[2], *(r[3:] if len(r) > 3 else ())) for r in runs)
        body += (f'<a:p><a:pPr algn="{align}"><a:lnSpc><a:spcPct val="{spc*1000}"/></a:lnSpc></a:pPr>{rr}</a:p>')
    i, ti = round(ins * E), round(tins * E)
    ln = _ln(line, lw, dash) if line else "<a:ln><a:noFill/></a:ln>"
    return _add(slide, f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
                       f'<p:spPr>{_xfrm(x, y, w, h)}<a:prstGeom prst="{prst}">{av}</a:prstGeom>{_fill(fill, alpha)}{ln}'
                       f'</p:spPr><p:txBody><a:bodyPr wrap="square" lIns="{i}" rIns="{i}" tIns="{ti}" bIns="{ti}" '
                       f'anchor="{anchor}"><a:noAutofit/></a:bodyPr><a:lstStyle/>{body}</p:txBody></p:sp>', before)


def shape(slide, name, x, y, w, h, prst="rect", fill=None, line=None, lw=12700, dash=None, adj=None, rot=0,
          alpha=None, lalpha=None, flipH=False, flipV=False, before=None, adjs=None):
    sid = next_id(slide)
    if adjs:
        av = "<a:avLst>" + "".join(f'<a:gd name="{k}" fmla="val {v}"/>' for k, v in adjs.items()) + "</a:avLst>"
    else:
        av = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>' if adj is not None else "<a:avLst/>"
    return _add(slide, f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
                       f'<p:spPr>{_xfrm(x, y, w, h, rot, flipH, flipV)}<a:prstGeom prst="{prst}">{av}</a:prstGeom>'
                       f'{_fill(fill, alpha)}{_ln(line, lw, dash, alpha=lalpha)}</p:spPr><p:txBody><a:bodyPr/><a:lstStyle/>'
                       f'<a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody></p:sp>', before)


def line(slide, name, x1, y1, x2, y2, color, lw=12700, dash=None, cap="rnd", head=None, tail=None, alpha=None,
         prst="line", before=None):
    """Straight (or elbow, prst='bentConnector3') connector from (x1,y1) to (x2,y2)."""
    sid = next_id(slide)
    x, y, w, h = min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1)
    fh, fv = x2 < x1, y2 < y1
    return _add(slide, f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
                       f'<p:spPr>{_xfrm(x, y, w, h, 0, fh, fv)}<a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>'
                       f'{_ln(color, lw, dash, cap, head, tail, alpha)}</p:spPr></p:cxnSp>', before)


def poly(slide, name, pts, color, lw=12700, dash=None, fill=None, closed=False, cap="rnd", alpha=None, before=None,
         tail=None):
    """Freeform polyline through absolute points (inches)."""
    sid = next_id(slide)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0, w, h = min(xs), min(ys), max(max(xs) - min(xs), 0.001), max(max(ys) - min(ys), 0.001)
    W, H = round(w * E), round(h * E)
    nofill = "" if fill else ' fill="none"'
    path = f'<a:moveTo><a:pt x="{round((pts[0][0]-x0)*E)}" y="{round((pts[0][1]-y0)*E)}"/></a:moveTo>'
    for px, py in pts[1:]:
        path += f'<a:lnTo><a:pt x="{round((px-x0)*E)}" y="{round((py-y0)*E)}"/></a:lnTo>'
    if closed:
        path += "<a:close/>"
    return _add(slide, f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
                       f'<p:spPr>{_xfrm(x0, y0, w, h)}<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/>'
                       f'<a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{W}" h="{H}"{nofill}>'
                       f'{path}</a:path></a:pathLst></a:custGeom>{_fill(fill)}'
                       f'{_ln(color, lw, dash, cap, tail=tail, alpha=alpha)}</p:spPr><p:txBody><a:bodyPr/><a:lstStyle/>'
                       f'<a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody></p:sp>', before)


def recolor_fill(shape, hexc):
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(hexc)


# ------------------------------------------------------------------ native animation
KIND = {"fade": ("10", "0", "fade"), "wipe_l": ("22", "8", "wipe(left)"), "wipe_r": ("22", "2", "wipe(right)"),
        "wipe_t": ("22", "1", "wipe(up)"), "wipe_b": ("22", "4", "wipe(down)"), "zoom": ("53", "16", "fade")}


class Ids:
    def __init__(self, start):
        self.n = start

    def __call__(self):
        self.n += 1
        return self.n


def _effect(ids, spid, kind, node, delay, dur):
    pid, sub, flt = KIND[kind]
    a, b = ids(), ids()
    extra = ""
    if kind == "zoom":
        extra = "".join(
            f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}" fill="hold"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>{at}</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:fltVal val="0"/></p:val></p:tav><p:tav tm="100000"><p:val>'
            f'<p:strVal val="#{at}"/></p:val></p:tav></p:tavLst></p:anim>' for at in ("ppt_w", "ppt_h"))
    c = ids()
    return (f'<p:par><p:cTn id="{a}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold" grpId="0" '
            f'nodeType="{node}"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr>'
            f'<p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl>'
            f'<p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>{extra}<p:animEffect transition="in" '
            f'filter="{flt}"><p:cBhvr><p:cTn id="{c}" dur="{dur}"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr>'
            f'</p:animEffect></p:childTnLst></p:cTn></p:par>')


def _group_xml(ids, stages, auto=False):
    """stages: list of lists of (shape, kind, delay_ms, dur_ms); stage k>0 starts After Previous."""
    gid = ids()
    cond = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if auto else "")
    out, t0 = "", 0
    for k, st in enumerate(stages):
        inner = ""
        for j, (shp, kind, delay, dur) in enumerate(st):
            node = ("afterEffect" if (auto or k > 0) else "clickEffect") if j == 0 else "withEffect"
            inner += _effect(ids, shp.shape_id, kind, node, delay, dur)
        out += (f'<p:par><p:cTn id="{ids()}" fill="hold"><p:stCondLst><p:cond delay="{t0}"/></p:stCondLst>'
                f'<p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>')
        t0 += max(d + u for _, _, d, u in st)
    return (f'<p:par><p:cTn id="{gid}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst>{out}'
            f'</p:childTnLst></p:cTn></p:par>')


def _bld(groups):
    seen, out = set(), ""
    for g in groups:
        for st in g["stages"]:
            for shp, *_ in st:
                if shp._element.tag == P + "sp" and shp.shape_id not in seen:
                    seen.add(shp.shape_id)
                    out += f'<p:bldP spid="{shp.shape_id}" grpId="0" animBg="1"/>'
    return out


def set_timing(slide, groups):
    """Replace the slide's timing. groups: [{'auto': bool, 'stages': [[(shape, kind, delay, dur), ...], ...]}]."""
    old = slide._element.find(P + "timing")
    if old is not None:
        old.getparent().remove(old)
    if not groups:
        return
    assert_single_entrances(groups, "set_timing")
    ids = Ids(2)
    body = "".join(_group_xml(ids, g["stages"], g.get("auto", False)) for g in groups)
    bl = _bld(groups)
    xml = (f'<p:timing xmlns:p="{NS["p"]}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" '
           f'nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" '
           f'nodeType="mainSeq"><p:childTnLst>{body}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" '
           f'delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" '
           f'delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par>'
           f'</p:tnLst>{"<p:bldLst>" + bl + "</p:bldLst>" if bl else ""}</p:timing>')
    el = parse_xml(xml)
    # timing goes after transition / before extLst
    sld = slide._element
    ext = sld.find(P + "extLst")
    if ext is not None:
        ext.addprevious(el)
    else:
        sld.append(el)


def append_groups(slide, groups):
    """Append click groups to an existing main sequence."""
    t = slide._element.find(P + "timing")
    if t is None:
        return set_timing(slide, groups)
    top = max(int(c.get("id")) for c in t.iter(P + "cTn"))
    ids = Ids(top)
    main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"][0].find(P + "childTnLst")
    for g in groups:
        main.append(parse_xml(f'<root xmlns:p="{NS["p"]}">{_group_xml(ids, g["stages"], g.get("auto", False))}</root>')[0])
    bl = t.find(P + "bldLst")
    if bl is None:
        bl = parse_xml(f'<p:bldLst xmlns:p="{NS["p"]}"/>')
        t.append(bl)
    have = {(b.get("spid"), b.get("grpId")) for b in bl}
    for g in groups:
        for st in g["stages"]:
            for shp, kind, *_ in st:
                gid = "1" if (kind == "fade_out" or isinstance(kind, tuple)) else "0"
                if shp._element.tag == P + "sp" and (str(shp.shape_id), gid) not in have:
                    have.add((str(shp.shape_id), gid))
                    bl.append(parse_xml(f'<p:bldP xmlns:p="{NS["p"]}" spid="{shp.shape_id}" grpId="{gid}" animBg="1"/>'))


def drop_targets(slide, shapes):
    """Remove the given shapes' effects (and empty containers) from the slide timing."""
    t = slide._element.find(P + "timing")
    if t is None:
        return
    ids = {str(s.shape_id) for s in shapes}
    for c in list(t.iter(P + "cTn")):
        if c.get("presetClass") and any(x.get("spid") in ids for x in c.iter(P + "spTgt")):
            par = c.getparent()
            par.getparent().remove(par)
    for b in list(t.iter(P + "bldP")):
        if b.get("spid") in ids:
            b.getparent().remove(b)


def clone_anim(slide, ref, new):
    """Give `new` the same entrance as `ref`, as a withEffect in the same click group."""
    t = slide._element.find(P + "timing")
    rid, nid = str(ref.shape_id), str(new.shape_id)
    pars = [c.getparent() for c in t.iter(P + "cTn") if c.get("presetClass") == "entr"
            and any(s.get("spid") == rid for s in c.iter(P + "spTgt"))]
    assert len(pars) == 1, (ref.name, len(pars))
    src = pars[0]
    dup = copy.deepcopy(src)
    top = max(int(c.get("id")) for c in t.iter(P + "cTn"))
    for c in dup.iter(P + "cTn"):
        top += 1
        c.set("id", str(top))
        if c.get("nodeType") in ("clickEffect", "afterEffect"):
            c.set("nodeType", "withEffect")
    for s in dup.iter(P + "spTgt"):
        s.set("spid", nid)
    src.addnext(dup)
    bl = t.find(P + "bldLst")
    if bl is not None and new._element.tag == P + "sp":
        bl.append(parse_xml(f'<p:bldP xmlns:p="{NS["p"]}" spid="{nid}" grpId="0" animBg="1"/>'))


def set_morph(slide, dur_ms=1000):
    """Morph transition (by object), with fade fallback."""
    sld = slide._element
    for tag in ("{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent", P + "transition"):
        for el in sld.findall(tag):
            sld.remove(el)
    xml = (f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
           f'xmlns:p="{NS["p"]}" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main">'
           f'<mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">'
           f'<p:transition spd="slow" p14:dur="{dur_ms}"><p159:morph option="byObject"/></p:transition></mc:Choice>'
           f'<mc:Fallback><p:transition spd="slow"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
    el = parse_xml(xml)
    anchor = sld.find(P + "timing")
    if anchor is None:
        anchor = sld.find(P + "extLst")
    if anchor is not None:
        anchor.addprevious(el)
    else:
        sld.append(el)


# ------------------------------------------------------------------ v3: exits, motion paths, regrouping
SW, SH = 13.333, 7.5


def _path_effect(ids, spid, pts, node, delay, dur):
    """Motion path through offsets (inches) from the layout position; pts[0] is usually (0, 0)."""
    a, b = ids(), ids()
    d = "M " + " L ".join(f"{x / SW:.5f} {y / SH:.5f}" for x, y in pts) + " E"
    return (f'<p:par><p:cTn id="{a}" presetID="0" presetClass="path" presetSubtype="0" accel="30000" decel="30000" '
            f'fill="hold" grpId="0" nodeType="{node}"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>'
            f'<p:animMotion origin="layout" path="{d}" pathEditMode="relative" rAng="0" ptsTypes="{"A" * len(pts)}">'
            f'<p:cBhvr><p:cTn id="{b}" dur="{dur}" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:rCtr x="0" y="0"/></p:animMotion></p:childTnLst></p:cTn></p:par>')


def _exit_effect(ids, spid, node, delay, dur):
    a, b, c = ids(), ids(), ids()
    return (f'<p:par><p:cTn id="{a}" presetID="10" presetClass="exit" presetSubtype="0" fill="hold" grpId="1" '
            f'nodeType="{node}"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst><p:animEffect '
            f'transition="out" filter="fade"><p:cBhvr><p:cTn id="{b}" dur="{dur}"/><p:tgtEl><p:spTgt spid="{spid}"/>'
            f'</p:tgtEl></p:cBhvr></p:animEffect><p:set><p:cBhvr><p:cTn id="{c}" dur="1" fill="hold"><p:stCondLst>'
            f'<p:cond delay="{max(dur - 1, 0)}"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to>'
            f'<p:strVal val="hidden"/></p:to></p:set></p:childTnLst></p:cTn></p:par>')


_effect_entr = _effect


def _effect(ids, spid, kind, node, delay, dur):      # noqa: F811  (dispatch on kind)
    if isinstance(kind, tuple) and kind[0] == "path":
        return _path_effect(ids, spid, kind[1], node, delay, dur)
    if kind == "fade_out":
        return _exit_effect(ids, spid, node, delay, dur)
    return _effect_entr(ids, spid, kind, node, delay, dur)


def _bld(groups):                                    # noqa: F811
    seen, out = set(), ""
    for g in groups:
        for st in g["stages"]:
            for shp, kind, *_ in st:
                if shp._element.tag != P + "sp":
                    continue
                gid = "1" if (kind == "fade_out" or isinstance(kind, tuple)) else "0"
                if (shp.shape_id, gid) not in seen:
                    seen.add((shp.shape_id, gid))
                    out += f'<p:bldP spid="{shp.shape_id}" grpId="{gid}" animBg="1"/>'
    return out


FILTER_KIND = {("10", "fade"): "fade", ("22", "wipe(left)"): "wipe_l", ("22", "wipe(right)"): "wipe_r",
               ("22", "wipe(up)"): "wipe_t", ("22", "wipe(down)"): "wipe_b", ("53", "fade"): "zoom"}


DEDUP_LOG = []


def dedupe_entrances(groups, like=None, tag=""):
    """One entrance per object per click group. A repeated entrance is a copy unless intended; for an object listed
    in `like` (clone -> reference object) the copy with the reference's kind and timing is kept, otherwise the first.
    Exits and motion paths are kept as they are."""
    like = like or {}
    for gi, g in enumerate(groups, 1):
        ent = [(si, ei, e) for si, st in enumerate(g["stages"]) for ei, e in enumerate(st)
               if not (e[1] == "fade_out" or isinstance(e[1], tuple))]
        by = {}
        for item in ent:
            by.setdefault(item[2][0].shape_id, []).append(item)
        drop = set()
        for sid, items in by.items():
            if len(items) < 2:
                continue
            name = items[0][2][0].name
            keep = items[0]
            ref = like.get(name)
            if ref:
                rk = [x[2] for x in ent if x[2][0].name == ref]
                if rk:
                    hit = [x for x in items if x[2][1:] == rk[0][1:]]
                    keep = hit[0] if hit else keep
            drop |= {(x[0], x[1]) for x in items if x is not keep}
        before = len(ent)
        g["stages"] = [[e for ei, e in enumerate(st) if (si, ei) not in drop] for si, st in enumerate(g["stages"])]
        g["stages"] = [st for st in g["stages"] if st]
        if drop:
            DEDUP_LOG.append((tag, gi, before, before - len(drop), len(by)))
    return groups


def read_effects(slide, dedupe=None, like=None, tag=""):
    """Existing main sequence as groups of stages of (shape, kind, delay, dur). Entrance/exit/path only.
    With dedupe (default), repeated entrances of one object in one click group are collapsed (dedupe_entrances)."""
    t = slide._element.find(P + "timing")
    if t is None:
        return []
    byid = {}
    for s in slide.shapes:
        byid[s.shape_id] = s
    main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"][0].find(P + "childTnLst")
    groups = []
    for gpar in main:
        gctn = gpar.find(P + "cTn")
        auto = any(c.get("evt") == "onBegin" for c in gctn.find(P + "stCondLst"))
        stages = []
        for spar in gctn.find(P + "childTnLst"):
            st = []
            for epar in [e for lst in spar.find(P + "cTn").findall(P + "childTnLst") for e in lst]:
                c = epar.find(P + "cTn")
                cls, pid = c.get("presetClass"), c.get("presetID")
                spid = int(c.find(".//" + P + "spTgt").get("spid"))
                delay = int(c.find(P + "stCondLst/" + P + "cond").get("delay"))
                durs = [int(x.get("dur")) for x in c.iter(P + "cTn") if x.get("dur") not in (None, "1", "indefinite")]
                dur = durs[0] if durs else 500
                if cls == "path":
                    m = c.find(".//" + P + "animMotion").get("path")
                    nums = [float(v) for v in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", m)]
                    pts = [(nums[i] * SW, nums[i + 1] * SH) for i in range(0, len(nums) - 1, 2)]
                    kind = ("path", pts)
                elif cls == "exit":
                    kind = "fade_out"
                else:
                    f = c.find(".//" + P + "animEffect")
                    kind = FILTER_KIND.get((pid, f.get("filter") if f is not None else ""), "fade")
                st.append((byid[spid], kind, delay, dur))
            stages.append(st)
        groups.append({"auto": auto, "stages": stages})
    if dedupe is None:
        dedupe = os.environ.get("TORS_NO_DEDUPE") != "1"
    return dedupe_entrances(groups, like, tag) if dedupe else groups


def assert_single_entrances(groups, where=""):
    for gi, g in enumerate(groups, 1):
        seen = set()
        for st in g["stages"]:
            for shp, kind, *_ in st:
                if kind == "fade_out" or isinstance(kind, tuple):
                    continue
                assert shp.shape_id not in seen, f"{where}: {shp.name} enters twice in click group {gi}"
                seen.add(shp.shape_id)


import os, re  # noqa: E401,E402


# ------------------------------------------------------------------ deck-animated: the deck's own "ascend" entrance
def _ascend_effect(ids, spid, node, delay, dur):
    a, b, c, d, e = ids(), ids(), ids(), ids(), ids()
    t = f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
    return (f'<p:par><p:cTn id="{a}" presetID="42" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" '
            f'nodeType="{node}"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr>'
            f'<p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{t}'
            f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to>'
            f'<p:strVal val="visible"/></p:to></p:set><p:animEffect transition="in" filter="fade"><p:cBhvr>'
            f'<p:cTn id="{c}" dur="{dur}"/>{t}</p:cBhvr></p:animEffect><p:anim calcmode="lin" valueType="num"><p:cBhvr>'
            f'<p:cTn id="{d}" dur="{dur}" fill="hold"/>{t}<p:attrNameLst><p:attrName>ppt_x</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="#ppt_x"/></p:val></p:tav><p:tav tm="100000"><p:val>'
            f'<p:strVal val="#ppt_x"/></p:val></p:tav></p:tavLst></p:anim><p:anim calcmode="lin" valueType="num">'
            f'<p:cBhvr><p:cTn id="{e}" dur="{dur}" decel="100000" fill="hold"/>{t}<p:attrNameLst><p:attrName>ppt_y'
            f'</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="#ppt_y+.05"/>'
            f'</p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#ppt_y"/></p:val></p:tav></p:tavLst></p:anim>'
            f'</p:childTnLst></p:cTn></p:par>')


_effect_v3 = _effect


def _effect(ids, spid, kind, node, delay, dur):      # noqa: F811
    if kind == "ascend":
        return _ascend_effect(ids, spid, node, delay, dur)
    return _effect_v3(ids, spid, kind, node, delay, dur)


def fix_first_nodes(slide):
    """After deleting effects: the first effect of every click group must start it (click/after), the others follow."""
    t = slide._element.find(P + "timing")
    if t is None:
        return
    main = [c for c in t.iter(P + "cTn") if c.get("nodeType") == "mainSeq"][0].find(P + "childTnLst")
    for gpar in list(main):
        gctn = gpar.find(P + "cTn")
        auto = any(c.get("evt") == "onBegin" for c in gctn.find(P + "stCondLst"))
        effs = [c for c in gctn.iter(P + "cTn") if c.get("presetClass")]
        if not effs:
            main.remove(gpar)
            continue
        for k, spar in enumerate(gctn.find(P + "childTnLst")):
            es = [e.find(P + "cTn") for lst in spar.find(P + "cTn").findall(P + "childTnLst") for e in lst]
            if not es:
                spar.getparent().remove(spar)
                continue
            for j, c in enumerate(es):
                if j == 0:
                    c.set("nodeType", "afterEffect" if (auto or k > 0) else "clickEffect")
                elif c.get("nodeType") in ("clickEffect", "afterEffect"):
                    c.set("nodeType", "withEffect")
