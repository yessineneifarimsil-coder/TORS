"""Small drawing + animation layer on top of python-pptx for the TORS'26 deck.

Two build modes share one scene description:
  * mode="anim"  : every object is drawn at its layout position; click-triggered
                   entrance / motion effects are written as native PowerPoint
                   timing XML (p:timing), plus Fade or Morph slide transitions.
  * mode="state" : a static snapshot.  For each slide label a click step is given
                   (default: final).  Objects that enter after that step are left
                   out and moved objects are drawn at their post-motion position.
                   Used for the static PDF (final states) and for build-state renders.
"""
import copy, uuid
from lxml import etree
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.dml import MSO_LINE
from pptx.oxml.ns import qn

IN = 914400
W, H = 13.333, 7.5
INF = 10 ** 6


def E(x):
    return Emu(int(round(x * IN)))


def rgb(h):
    return RGBColor.from_string(h)


# ----------------------------------------------------------------- palette
C = dict(
    navy="12283A", navy2="1B3A52", ink="1D2B36", grey="5B6B75", grey2="8A99A3",
    rule="D6D9D4", tile="EDEEE9", bg="F7F6F1", white="FFFFFF", paper2="EFEDE5",
    teal="1B7F79", teal_l="D6ECE9", teal_d="11605B",
    sp="6D4C9F", sp_l="E8E1F3", sp_d="4E3577",
    dtt="B87A12", dtt_l="F6E9CE", dtt_d="7E520A",
    teco="4F8A2B", teco_l="E2EFD9", teco_d="35601C",
    coral="C2503A", coral_l="F7E1DC",
    # dark-slide variants (same hue, lifted for contrast on navy)
    d_text="F2F5F7", d_muted="A9BBC6", d_line="5F7C8E", d_sp="A58BD8", d_dtt="E6A93F",
    d_teco="86BF63", d_teal="4FC2B8",
)
POLCOL = {"SP": C["sp"], "DTT": C["dtt"], "TECO10": C["teco"]}
POLCOL_L = {"SP": C["sp_l"], "DTT": C["dtt_l"], "TECO10": C["teco_l"]}
POLCOL_D = {"SP": C["sp_d"], "DTT": C["dtt_d"], "TECO10": C["teco_d"]}
POLSHAPE = {"SP": MSO_SHAPE.OVAL, "DTT": MSO_SHAPE.ISOSCELES_TRIANGLE, "TECO10": MSO_SHAPE.DIAMOND}
HEAD, BODY = "Cambria", "Calibri"

NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"


class Deck:
    def __init__(self, mode="anim", steps=None):
        self.mode = mode
        self.steps = steps or {}
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = E(W), E(H)
        self.blank = self.prs.slide_layouts[6]
        self.slides = []          # (label, slide)
        self.by_label = {}
        self.anims = {}           # label -> list of dict(click, kind, sid, delay, dur, extra, name, tag)
        self.trans = {}           # label -> ("fade"|"morph", dur_ms)
        self.links = []           # (shape, target_label)
        self.cur = None
        self.notes = {}
        self.meta = {}

    # ------------------------------------------------------------ slides
    def slide(self, label, dark=False, transition=("fade", 400), hidden=False):
        s = self.prs.slides.add_slide(self.blank)
        self.hidden = getattr(self, "hidden", {})
        self.hidden[label] = hidden
        bg = s.background.fill
        bg.solid()
        bg.fore_color.rgb = rgb(C["navy"] if dark else C["bg"])
        self.slides.append((label, s))
        self.by_label[label] = s
        self.anims[label] = []
        self.trans[label] = transition
        self.cur = label
        self.dark = dark
        return s

    @property
    def s(self):
        return self.by_label[self.cur]

    def step(self):
        if self.mode == "anim":
            return None
        return self.steps.get(self.cur, INF)

    def visible(self, at):
        st = self.step()
        return st is None or at is None or at <= st

    def moved(self, move):
        """move=(click, dx, dy). In state mode return offset to apply."""
        if not move:
            return 0.0, 0.0
        st = self.step()
        if st is None:
            return 0.0, 0.0
        k, dx, dy = move[:3]
        return (dx, dy) if k <= st else (0.0, 0.0)

    def reg(self, shape, at=None, eff="fade", delay=0, dur=500, move=None, tag=""):
        if self.mode != "anim" or shape is None:
            return shape
        sid = shape.shape_id
        if at:
            self.anims[self.cur].append(dict(click=at, kind=eff, sid=sid, delay=delay, dur=dur,
                                             name=shape.name, tag=tag, el=shape._element.tag))
        if move:
            k, dx, dy = move[:3]
            self.anims[self.cur].append(dict(click=k, kind="motion", sid=sid, delay=delay, dur=move_dur(move),
                                             name=shape.name, tag=tag, dx=dx, dy=dy, el=shape._element.tag))
        return shape

    def link(self, shape, target):
        self.links.append((shape, target))

    def resolve_links(self):
        for shape, target in self.links:
            if shape is None:
                continue
            if target == "LAST":
                cnv = shape._element.find(".//" + qn("p:cNvPr"))
                h = etree.SubElement(cnv, qn("a:hlinkClick"))
                h.set(qn("r:id"), "")
                h.set("action", "ppaction://hlinkshowjump?jump=lastslideviewed")
            elif target in self.by_label:
                shape.click_action.target_slide = self.by_label[target]


def move_dur(move):
    return move[3] if len(move) > 3 else 900


# ------------------------------------------------------------------ drawing
def _noshadow(shape):
    """No shadow, and no theme style reference: PowerPoint honours an empty effectLst, but LibreOffice
    still draws the style's effectRef shadow, so the p:style element is removed (all fills, lines and
    text colours are set explicitly)."""
    try:
        shape.shadow.inherit = False
    except Exception:
        pass
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)


def box(D, x, y, w, h, fill=None, line=None, lw=1.0, shape=MSO_SHAPE.RECTANGLE, name=None,
        dash=None, radius=None, at=None, eff="fade", delay=0, dur=500, move=None, rot=0, parent=None):
    if not D.visible(at):
        return None
    ox, oy = D.moved(move)
    shapes = parent.shapes if parent is not None else D.s.shapes
    sh = shapes.add_shape(shape, E(x + ox), E(y + oy), E(w), E(h))
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        if dash:
            sh.line.dash_style = dash
    else:
        sh.line.fill.background()
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    if rot:
        sh.rotation = rot
    _noshadow(sh)
    if sh.has_text_frame:
        sh.text_frame.text = ""
    if name:
        sh.name = name
    return D.reg(sh, at, eff, delay, dur, move)


def text(D, x, y, w, h, paras, size=22, color=None, bold=False, font=BODY, align="l", anchor="t",
         name=None, at=None, eff="fade", delay=0, dur=500, move=None, italic=False, spacing=None,
         fill=None, line=None, lw=1.0, shape=None, radius=None, margin=0.0, after=0, parent=None):
    """paras: str | list of paragraphs; a paragraph is str or list of runs (text, opts)."""
    if not D.visible(at):
        return None
    ox, oy = D.moved(move)
    if color is None:
        color = C["d_text"] if D.dark else C["ink"]
    shapes = parent.shapes if parent is not None else D.s.shapes
    if shape is None and fill is None and line is None:
        sh = shapes.add_textbox(E(x + ox), E(y + oy), E(w), E(h))
    else:
        sh = shapes.add_shape(shape or MSO_SHAPE.RECTANGLE, E(x + ox), E(y + oy), E(w), E(h))
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        else:
            sh.line.fill.background()
        if radius is not None:
            sh.adjustments[0] = radius
        _noshadow(sh)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    m = E(margin)
    tf.margin_left = tf.margin_right = m
    tf.margin_top = tf.margin_bottom = E(margin * 0.5) if margin else 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    if isinstance(paras, str):
        paras = [paras]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        if spacing:
            p.line_spacing = spacing
        if after:
            p.space_after = Pt(after)
        runs = [para] if isinstance(para, (str, tuple)) else para
        for r in runs:
            if isinstance(r, str):
                t, o = r, {}
            else:
                t, o = r
            run = p.add_run()
            run.text = t
            f = run.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", italic)
            f.color.rgb = rgb(o.get("color", color))
            if o.get("sub"):
                run._r.get_or_add_rPr().set("baseline", "-25000")
    if name:
        sh.name = name
    return D.reg(sh, at, eff, delay, dur, move)


def line(D, x1, y1, x2, y2, color, lw=1.5, dash=None, arrow=False, name=None, at=None, eff="fade",
         delay=0, dur=500, move=None, head="triangle", parent=None):
    if not D.visible(at):
        return None
    ox, oy = D.moved(move)
    shapes = parent.shapes if parent is not None else D.s.shapes
    cx = shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1 + ox), E(y1 + oy), E(x2 + ox), E(y2 + oy))
    cx.line.color.rgb = rgb(color)
    cx.line.width = Pt(lw)
    if dash:
        cx.line.dash_style = dash
    if arrow:
        ln = cx.line._get_or_add_ln()
        te = etree.SubElement(ln, qn("a:tailEnd"))
        te.set("type", head); te.set("w", "med"); te.set("len", "med")
    st = cx._element.find(qn("p:style"))
    if st is not None:
        cx._element.remove(st)
    if name:
        cx.name = name
    return D.reg(cx, at, eff, delay, dur, move)


def sym(D, pol, cx, cy, size, name=None, dark=False, at=None, eff="fade", delay=0, dur=500, move=None,
        outline=None, parent=None):
    col = {"SP": C["d_sp"], "DTT": C["d_dtt"], "TECO10": C["d_teco"]}[pol] if dark else POLCOL[pol]
    h = size if pol != "DTT" else size * 0.92
    w = size if pol != "TECO10" else size * 1.05
    return box(D, cx - w / 2, cy - h / 2, w, h, fill=col, line=outline, lw=1.5, shape=POLSHAPE[pol],
               name=name, at=at, eff=eff, delay=delay, dur=dur, move=move, parent=parent)


def picture(D, path, x, y, w=None, h=None, name=None, descr=None, at=None):
    if not D.visible(at):
        return None
    pic = D.s.shapes.add_picture(path, E(x), E(y), E(w) if w else None, E(h) if h else None)
    if name:
        pic.name = name
    if descr:
        pic._element.nvPicPr.cNvPr.set("descr", descr)
    return D.reg(pic, at)


# ---------------------------------------------------------------- timing XML
def _effect_xml(a, ids, node_type):
    sid = a["sid"]
    tgt = f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>'
    i0 = next(ids)
    k = a["kind"]
    if k == "motion":
        dx, dy = a["dx"] / W, a["dy"] / H
        i1 = next(ids)
        return (f'<p:par><p:cTn id="{i0}" presetID="0" presetClass="path" presetSubtype="0" accel="50000" '
                f'decel="50000" fill="hold" grpId="1" nodeType="{node_type}"><p:stCondLst><p:cond delay="{a["delay"]}"/>'
                f'</p:stCondLst><p:childTnLst><p:animMotion origin="layout" path="M 0 0 L {dx:.5f} {dy:.5f} E" '
                f'pathEditMode="relative" rAng="0" ptsTypes="AA"><p:cBhvr><p:cTn id="{i1}" dur="{a["dur"]}" fill="hold"/>'
                f'{tgt}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst>'
                f'</p:cBhvr><p:rCtr x="{int(dx*50000)}" y="{int(dy*50000)}"/></p:animMotion></p:childTnLst></p:cTn></p:par>')
    preset, sub, filt = {"fade": (10, 0, "fade"), "appear": (1, 0, None),
                         "wipe_left": (22, 8, "wipe(left)"), "wipe_up": (22, 4, "wipe(down)")}[k]
    i1 = next(ids)
    s = (f'<p:par><p:cTn id="{i0}" presetID="{preset}" presetClass="entr" presetSubtype="{sub}" fill="hold" '
         f'grpId="0" nodeType="{node_type}"><p:stCondLst><p:cond delay="{a["delay"]}"/></p:stCondLst><p:childTnLst>'
         f'<p:set><p:cBhvr><p:cTn id="{i1}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
         f'</p:cTn>{tgt}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
         f'<p:to><p:strVal val="visible"/></p:to></p:set>')
    if filt:
        i2 = next(ids)
        s += (f'<p:animEffect transition="in" filter="{filt}"><p:cBhvr><p:cTn id="{i2}" dur="{a["dur"]}"/>'
              f'{tgt}</p:cBhvr></p:animEffect>')
    return s + '</p:childTnLst></p:cTn></p:par>'


def timing_xml(anims):
    if not anims:
        return None
    clicks = sorted({a["click"] for a in anims})
    assert clicks == list(range(1, len(clicks) + 1)), f"click numbering gap {clicks}"
    counter = iter(range(3, 100000))
    pars = []
    for k in clicks:
        group = [a for a in anims if a["click"] == k]
        outer, inner = next(counter), next(counter)
        effs = "".join(_effect_xml(a, counter, "clickEffect" if j == 0 else "withEffect")
                       for j, a in enumerate(group))
        pars.append(f'<p:par><p:cTn id="{outer}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
                    f'<p:childTnLst><p:par><p:cTn id="{inner}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                    f'<p:childTnLst>{effs}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = []
    seen = set()
    for a in anims:
        if a["el"].endswith("}sp"):
            g = "1" if a["kind"] == "motion" else "0"
            if (a["sid"], g) not in seen:
                seen.add((a["sid"], g))
                bld.append(f'<p:bldP spid="{a["sid"]}" grpId="{g}" animBg="1"/>')
    x = (f'<p:timing xmlns:p="{NS["p"]}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
         f'<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
         f'<p:childTnLst>{"".join(pars)}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0">'
         f'<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0">'
         f'<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
         + (f'<p:bldLst>{"".join(bld)}</p:bldLst>' if bld else '') + '</p:timing>')
    return etree.fromstring(x)


def transition_xml(kind, dur):
    if kind == "morph":
        x = (f'<mc:AlternateContent xmlns:mc="{MC}" xmlns:p="{NS["p"]}" xmlns:p14="{P14}">'
             f'<mc:Choice xmlns:p159="{P159}" Requires="p159"><p:transition spd="slow" p14:dur="{dur}">'
             f'<p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback>'
             f'<p:transition spd="slow"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
    else:
        x = (f'<mc:AlternateContent xmlns:mc="{MC}" xmlns:p="{NS["p"]}" xmlns:p14="{P14}">'
             f'<mc:Choice Requires="p14"><p:transition spd="fast" p14:dur="{dur}"><p:fade/></p:transition>'
             f'</mc:Choice><mc:Fallback><p:transition spd="fast"><p:fade/></p:transition></mc:Fallback>'
             f'</mc:AlternateContent>')
    return etree.fromstring(x)


def finalize(D, sections, custom_shows, theme=True):
    """Write timing, transitions, links, notes, sections and custom shows."""
    D.resolve_links()
    for label, s in D.slides:
        sld = s._element
        clr = sld.find(qn("p:clrMapOvr"))
        anchor = clr if clr is not None else sld.find(qn("p:cSld"))
        idx = list(sld).index(anchor) + 1
        if D.mode == "anim" and getattr(D, "hidden", {}).get(label):
            sld.set("show", "0")
        if D.mode == "anim":
            kind, dur = D.trans[label]
            sld.insert(idx, transition_xml(kind, dur)); idx += 1
            t = timing_xml(D.anims[label])
            if t is not None:
                sld.insert(idx, t)
        if label in D.notes:
            s.notes_slide.notes_text_frame.text = D.notes[label]
    pres = D.prs.part._element
    # slide id + rel id per label
    sid_list = pres.find(qn("p:sldIdLst"))
    ids = {}
    for (label, _), el in zip(D.slides, sid_list):
        ids[label] = (el.get("id"), el.get(qn("r:id")))
    # custom shows (before defaultTextStyle)
    if custom_shows:
        csl = etree.SubElement(pres, qn("p:custShowLst"))
        for i, (name, labels) in enumerate(custom_shows):
            cs = etree.SubElement(csl, qn("p:custShow")); cs.set("name", name); cs.set("id", str(i))
            sl = etree.SubElement(cs, qn("p:sldLst"))
            for lb in labels:
                e = etree.SubElement(sl, qn("p:sld")); e.set(qn("r:id"), ids[lb][1])
        dts = pres.find(qn("p:defaultTextStyle"))
        if dts is not None:
            dts.addprevious(csl)
    # sections (p14) in presentation extLst
    ext_lst = pres.find(qn("p:extLst"))
    if ext_lst is None:
        ext_lst = etree.SubElement(pres, qn("p:extLst"))
    ext = etree.SubElement(ext_lst, qn("p:ext")); ext.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    sl = etree.SubElement(ext, f"{{{P14}}}sectionLst", nsmap={"p14": P14})
    for name, labels in sections:
        sec = etree.SubElement(sl, f"{{{P14}}}section"); sec.set("name", name)
        sec.set("id", "{" + str(uuid.uuid5(uuid.NAMESPACE_DNS, "tors26-" + name)).upper() + "}")
        lst = etree.SubElement(sec, f"{{{P14}}}sldIdLst")
        for lb in labels:
            e = etree.SubElement(lst, f"{{{P14}}}sldId"); e.set("id", ids[lb][0])
    if theme:
        set_theme_fonts(D.prs)


def set_theme_fonts(prs):
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    master = prs.slide_master
    tp = master.part.part_related_by(RT.THEME)
    root = etree.fromstring(tp.blob)
    a = NS["a"]
    for tag, face in (("majorFont", HEAD), ("minorFont", BODY)):
        f = root.find(f".//{{{a}}}{tag}/{{{a}}}latin")
        if f is not None:
            f.set("typeface", face)
    cs = root.find(f".//{{{a}}}clrScheme")
    if cs is not None:
        cs.set("name", "TORS26")
        for tag, val in (("dk2", C["navy"]), ("lt2", C["bg"]), ("accent1", C["teal"]), ("accent2", C["sp"]),
                         ("accent3", C["dtt"]), ("accent4", C["teco"]), ("accent5", C["coral"]),
                         ("accent6", C["grey"])):
            el = cs.find(f"{{{a}}}{tag}")
            if el is not None:
                for ch in list(el):
                    el.remove(ch)
                s = etree.SubElement(el, f"{{{a}}}srgbClr"); s.set("val", val)
    tp._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
