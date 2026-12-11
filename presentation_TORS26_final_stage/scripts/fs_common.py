"""Shared design system for TORS26_Conference_Final_Stage.pptx: palette, header, section tracker, demand rails."""
import copy, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from pptx.oxml import parse_xml
from lib import *          # noqa: F401,F403
import lib

# ------------------------------------------------------------------ palette (the v2 deck's)
NV, GR, MU, PN, LN = "0F1B2D", "52627A", "8592A6", "F1F4F9", "E6EAF0"
SPc, DTc, TEc, RD, PK, TR, AMB, TT, RDL = ("F2A33A", "0E8FA3", "1F9D68", "D93F44", "EC5C93", "2B3B5C", "B36B00",
                                           "0B7A8C", "FDEDEE")
MU2, DK, DK2, DKL, ICE = "6B7A90", "0B1426", "1B2A44", "3A4B6A", "AFC3D6"
R2c = "6F55A8"                    # rule R2 (a selector, not a policy): violet, never a policy colour
GRN_T = "167A50"                  # text green for ties
POL = {"SP": SPc, "DTT": DTc, "TECO10": TEc}

BOLD = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", 1000)
REG = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf", 1000)


def tw(t, pt, bold=True):
    """Text width in inches (Carlito = Calibri metrics)."""
    return (BOLD if bold else REG).getlength(t) / 1000 * pt / 72


def fits(t, pt, w, bold=True):
    return tw(t, pt, bold) <= w


# ------------------------------------------------------------------ text editing
def set_runs(shape, paras, align=None, spc=None, anchor=None):
    """Replace the shape's paragraphs. paras: list of paragraphs, each a list of (text, pt, color[, bold[, italic]])."""
    tb = shape._element.find(P + "txBody")
    for p in tb.findall(A + "p"):
        tb.remove(p)
    if anchor:
        tb.find(A + "bodyPr").set("anchor", anchor)
    for runs in paras:
        al = f' algn="{align}"' if align else ""
        ls = f'<a:lnSpc><a:spcPct val="{spc * 1000}"/></a:lnSpc>' if spc else ""
        rr = "".join(lib._run(r[0], r[1] * 100, r[2], *(r[3:] if len(r) > 3 else ())) for r in runs)
        tb.append(parse_xml(f'<a:p xmlns:a="{NS["a"]}"><a:pPr marL="0" indent="0"{al}>{ls}<a:buNone/></a:pPr>'
                            f'{rr}</a:p>'))


def wipe(slide, keep=()):
    """Remove every shape except those named in keep (and the slide-number placeholder); drop the timing."""
    for s in list(slide.shapes):
        if s.name in keep or s.name.startswith("Slide Number"):
            continue
        s._element.getparent().remove(s._element)
    t = slide._element.find(P + "timing")
    if t is not None:
        slide._element.remove(t)


def find(slide, name):
    hits = [s for s in slide.shapes if s.name == name]
    return hits[0] if hits else None


def header(slide, chip=None, title=None, kicker=None, dark=False, title_pt=36):
    c, t, k = find(slide, "!!Chip"), find(slide, "!!Title"), find(slide, "!!Kicker")
    if chip is not None:
        set_runs(c, [[(chip, 11, "5FC4D3" if dark else TT, True)]])
        c._element.find(P + "txBody").find(A + "p").find(A + "r").find(A + "rPr").set("spc", "200")
        geom(c, width=7.3)
    if title is not None:
        assert fits(title, title_pt, 12.13), (title, tw(title, title_pt))
        set_runs(t, [[(title, title_pt, "FFFFFF" if dark else NV, True)]])
        geom(t, left=0.60, top=0.60, width=12.13, height=0.72)
    if kicker is not None:
        if k is None:
            k = text(slide, "!!Kicker", 0.60, 1.36, 12.13, 0.42, [[(kicker, 16, ICE if dark else GR)]])
        else:
            set_runs(k, [[(kicker, 16, ICE if dark else GR)]])
            geom(k, left=0.60, top=1.36, width=12.13, height=0.42)
        assert fits(kicker, 16, 12.13 * 2, bold=False), kicker
    return c, t, k


def source(slide, txt, dark=False):
    s = find(slide, "source")
    if s is None:
        s = text(slide, "source", 0.60, 6.98, 11.30, 0.32, [[(txt, 9.5, MU)]], anchor="b")
    else:
        set_runs(s, [[(txt, 9.5, "6F7F99" if dark else MU)]])
    assert fits(txt, 9.5, 11.30, bold=False), (txt, tw(txt, 9.5, False))
    return s


TRK = [("Policy choice", 1.42), ("Decision value", 1.56), ("Validation", 1.18)]
TRK_X0 = 12.73 - sum(w for _, w in TRK) - 2 * 0.22


def tracker(slide, active, dark=False):
    """Three section labels, same place on every content slide; the active one is lit. !!Trk1-3 for Morph."""
    x, y, h = TRK_X0, 0.22, 0.34
    out = []
    for k, (lab, w) in enumerate(TRK, 1):
        on = k == active
        if dark:
            fill, line, col = (DTc if on else DK), (DTc if on else DKL), ("FFFFFF" if on else ICE)
        else:
            fill, line, col = (NV if on else "FFFFFF"), (NV if on else "C3CBD8"), ("FFFFFF" if on else MU2)
        if k > 1:
            lib.line(slide, f"trk_c{k - 1}", x - 0.22, y + h / 2, x, y + h / 2, DKL if dark else "C3CBD8", lw=12700)
        out.append(text(slide, f"!!Trk{k}", x, y, w, h, [[(lab, 12, col, on)]], align="ctr", anchor="ctr", fill=fill,
                        line=line, prst="roundRect", lw=9525, adj=50000))
        x += w + 0.22
    return out


def pill(slide, name, x, y, w, h, label, color, pt=16, tcol="FFFFFF", bold=True):
    return text(slide, name, x, y, w, h, [[(label, pt, tcol, bold)]], align="ctr", anchor="ctr", fill=color,
                prst="roundRect", adj=50000)


def to_back(shp, slide, after=None):
    """Move a shape to the back of the z-order (or just after `after`)."""
    el = shp._element
    tree = el.getparent()
    tree.remove(el)
    if after is not None:
        after._element.addnext(el)
    else:
        tree.insert(2, el)


# ------------------------------------------------------------------ demand rails (rule slide and exception slide)
RX0, RX1, RQ0, RQ1 = 3.20, 12.30, 720, 1680
qx = lambda q: RX0 + (q - RQ0) * (RX1 - RX0) / (RQ1 - RQ0)


def rail(slide, tag, y, thr, label, sub, h=0.52, pt=18):
    """R2's zones on one plan: SP up to and including thr, DTT above. Returns the shapes."""
    s = []
    s.append(text(slide, f"{tag}_lab", 0.60, y - 0.02, 2.45, 0.34, [[(label, 17, NV, True)]]))
    s.append(text(slide, f"{tag}_sub", 0.60, y + 0.30, 2.45, 0.28, [[(sub, 12, GR)]]))
    s.append(text(slide, f"{tag}_sp", RX0, y, qx(thr) - RX0, h, [[("SP", pt, NV, True)]], align="ctr", anchor="ctr",
                  fill=SPc))
    s.append(text(slide, f"{tag}_dtt", qx(thr), y, RX1 - qx(thr), h, [[("DTT", pt, "FFFFFF", True)]], align="ctr",
                  anchor="ctr", fill=DTc))
    return s


def threshold(slide, tag, y0, y1, thr, label, pt=16, above=True, w=2.6):
    ln = lib.line(slide, f"{tag}_thr", qx(thr), y0, qx(thr), y1, NV, lw=28575, dash="dash")
    t = text(slide, f"{tag}_thr_t", qx(thr) - w / 2, (y0 - 0.36) if above else (y1 + 0.04), w, 0.32,
             [[(label, pt, NV, True)]], align="ctr")
    return ln, t


def kill(slide, name):
    """Remove an animated shape cleanly: its effects first, then the shape."""
    x = find(slide, name)
    if x is None:
        return
    drop_targets(slide, [x])
    fix_first_nodes(slide)
    remove(x)


def set_fade(slide):
    sld = slide._element
    for tag in ("{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent", P + "transition"):
        for el in sld.findall(tag):
            sld.remove(el)
    el = parse_xml(f'<p:transition xmlns:p="{NS["p"]}" spd="med"><p:fade/></p:transition>')
    anchor = sld.find(P + "timing")
    if anchor is None:
        anchor = sld.find(P + "extLst")
    if anchor is not None:
        anchor.addprevious(el)
    else:
        sld.append(el)
