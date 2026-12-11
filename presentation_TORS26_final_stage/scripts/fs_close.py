"""Slides 23-24 and the backups of the Final Stage deck."""
from fs_common import *   # noqa: F401,F403


def mini_network(src, dst, K, ox, oy):
    """Scaled copy of the operator-slide network for a dark slide: the restricted lower corridor in light teal."""
    X0, Y0 = 0.62, 2.25
    LOWER = {"!!net_12", "!!net_20", "!!net_21", "!!net_22", "!!net_13"}
    for x in src.shapes:
        if not x.name.startswith("!!net_"):
            continue
        el = copy.deepcopy(x._element)
        el.xpath("./*[1]/p:cNvPr")[0].set("id", str(next_id(dst)))
        el.xpath("./*[1]/p:cNvPr")[0].set("name", "mini" + x.name[6:])
        off, ext = el.xpath("./p:spPr/a:xfrm/a:off")[0], el.xpath("./p:spPr/a:xfrm/a:ext")[0]
        L, T, W, H = x.left / E, x.top / E, x.width / E, x.height / E
        if x.name in ("!!net_38", "!!net_39") or (W > 0.15 and abs(W - H) < 0.01):
            d = 0.34 if x.name in ("!!net_38", "!!net_39") else 0.12
            cx, cy = ox + (L + W / 2 - X0) * K, oy + (T + H / 2 - Y0) * K
            off.set("x", str(round((cx - d / 2) * E))); off.set("y", str(round((cy - d / 2) * E)))
            ext.set("cx", str(round(d * E))); ext.set("cy", str(round(d * E)))
            for rpr in el.iter(A + "rPr"):
                rpr.set("sz", "1100")
            if x.name in ("!!net_38", "!!net_39"):
                for sf in el.xpath("./p:spPr/a:solidFill/a:srgbClr"):
                    sf.set("val", DTc)
                for ln in el.iter(A + "ln"):
                    for c in ln.iter(A + "srgbClr"):
                        c.set("val", DTc)
            else:
                for sf in el.xpath("./p:spPr/a:solidFill/a:srgbClr"):
                    sf.set("val", DK)
                for ln in el.iter(A + "ln"):
                    ln.set("w", "12700")
                    for c in ln.iter(A + "srgbClr"):
                        c.set("val", ICE)
        else:
            off.set("x", str(round((ox + (L - X0) * K) * E))); off.set("y", str(round((oy + (T - Y0) * K) * E)))
            ext.set("cx", str(round(W * K * E))); ext.set("cy", str(round(H * K * E)))
            for ln in el.iter(A + "ln"):
                w = int(ln.get("w", "12700"))
                col = ln.find(A + "solidFill/" + A + "srgbClr")
                if x.name in LOWER:
                    ln.set("w", "44450"); col is not None and col.set("val", "5FC4D3")
                elif x.name in ("!!net_23", "!!net_24"):
                    ln.set("w", "12700"); col is not None and col.set("val", "2A3A58")
                elif x.name == "!!net_25":
                    ln.set("w", "63500")
                else:
                    ln.set("w", str(max(9525, int(w * 0.6)))); col is not None and col.set("val", "5B6B85")
        dst.shapes._spTree.append(el)


def takeaways(s, src):
    wipe(s, keep=("!!Chip", "!!Title"))
    header(s, chip="TAKEAWAYS", title="What this benchmark justifies", dark=True)
    mini_network(src, s, 0.56, 0.60, 2.35)
    text(s, "mini_dem", 0.30, 2.62, 1.35, 0.32, [[("1,200 veh/h", 12, "FFFFFF", True)]], align="ctr", anchor="ctr",
         fill=DK2, prst="roundRect", adj=50000)
    k = 0.032
    for j, (lab, ew, ns, y, res, col) in enumerate((("balanced", 26, 26, 4.45, "→ DTT", "5FC4D3"),
                                                    ("arterial priority", 36, 16, 4.92, "→ SP = TECO10", SPc))):
        text(s, f"mini_pl{j}", 0.60, y, 1.45, 0.36, [[(lab, 12, ICE)]], anchor="ctr")
        text(s, f"mini_ew{j}", 2.05, y + 0.04, ew * k, 0.28, [[(f"{ew} s", 10, NV, True)]], align="ctr",
             anchor="ctr", fill="E6EAF0")
        text(s, f"mini_ns{j}", 2.05 + ew * k, y + 0.04, ns * k, 0.28, [[(f"{ns} s", 10, "FFFFFF", True)]],
             align="ctr", anchor="ctr", fill="5B6B85")
        text(s, f"mini_res{j}", 2.05 + 52 * k + 0.10, y, 1.45, 0.36, [[(res, 13, col, True)]], anchor="ctr")
    text(s, "mini_cap", 0.60, 5.42, 4.2, 0.50, [[("The opening case: same traffic, green split changed, best policy "
                                                  "changed.", 12.5, ICE)]], spc=95)
    T = [("01", "POLICY CHOICE", "The signal plan alone can reverse which routing policy is best."),
         ("02", "DECISION VALUE", "Knowing demand and the signal plan is enough: one threshold per plan recovers "
                                  "most of the gain on the original grid, about 13 s and 31 g of CO₂ per vehicle "
                                  "versus fixed DTT."),
         ("03", "VALIDATION", "New demands confirm the value and locate one limit: arterial priority, central "
                              "restriction, 1,320 veh/h, where R2 picks SP but DTT is best.")]
    rows = []
    for j, (num, lab, body) in enumerate(T):
        y = 1.98 + j * 1.28
        bg = shape(s, f"tk{j}_bg", 5.05, y, 7.68, 1.16, prst="roundRect", fill=DK2, adj=8000)
        c = text(s, f"tk{j}_n", 5.25, y + 0.25, 0.66, 0.66, [[(num, 15, "FFFFFF", True)]], align="ctr", anchor="ctr",
                 fill=DK, line=DTc, prst="ellipse", lw=28575)
        t = text(s, f"tk{j}_t", 6.12, y + 0.06, 6.45, 1.04, [[(lab, 11, "5FC4D3", True)], [(body, 15.5, "FFFFFF")]],
                 anchor="ctr", spc=93)
        rows.append([(bg, "fade", 0, 400), (c, "fade", 0, 400), (t, "ascend", 100, 500)])
    sc = text(s, "scope", 0.60, 6.02, 12.13, 0.70,
              [[("Scope: one synthetic network · one primary O–D flow · three paired seeds. ", 14, ICE, True),
                ("Outside the studied range, falling back to a fixed policy is a strategy still to test.", 14, ICE)]],
              anchor="ctr", spc=95)
    source(s, "Source: paper §6.4, §6.7, §6.10, §7; additional campaign E5 (extended version, §6.8).", dark=True)
    set_timing(s, [{"auto": True, "stages": [rows[0]]}, {"stages": [rows[1]]},
                   {"stages": [rows[2], [(sc, "fade", 0, 400)]]}])


def thanks(s):
    t = find(s, "Text 0")
    set_runs(t, [[("Thank you for your attention", 44, "FFFFFF", True)]], spc=90)
    geom(t, top=1.55, height=1.62)
    q = find(s, "q")
    geom(q, top=3.28)
    w = find(s, "who")
    set_runs(w, [[("Mohamed Yassine Neifar", 16, "FFFFFF", True)],
                 [("Thesis supervisor: Ahmed Frikha  ·  co-supervisor: Nadir Farhi", 13, ICE)],
                 [("University of Sfax  ·  Université Gustave Eiffel", 13, ICE)]], spc=100)
    geom(w, top=4.10, height=1.05)
    c = find(s, "conf")
    set_runs(c, [[("IC_TORS’26", 12, "5FC4D3", True)]])
    geom(c, top=5.35)


BK_SRC = {25: "Source: paper §4.3, §6.8, §6.9, Table 6.",
          26: "Source: paper Table 3, §5.5, §6.3; columns 1,080 and 1,320: additional campaign E5 (extended version, "
              "Table 4).",
          27: "Source: paper §4.4, §4.6, §6.7, Table 6; last row: additional campaign E5 (extended version, §5.3, "
              "Table 7).",
          29: "Source: paper §4.1, Table 1, §6.10.",
          30: "Source: paper §4.2, §5.2, §6.9."}


def backups(SL):
    for n, t in BK_SRC.items():
        source(SL[n - 1], t)
    # A4: the protocol in the same terms as A3 (selector refitted per fold; scoring references fixed)
    k = find(SL[27], "!!Kicker")
    old = k.text_frame.text
    assert old.startswith("Leave-one-context-out, everything refitted"), old
    set_runs(k, [[("Leave-one-context-out: the selector is refitted in each fold, decisions are scored with fixed "
                   "benchmark references; regret in cost units", 15, GR, False, True)]])
    nf = SL[26].notes_slide.notes_text_frame
    t = nf.text
    a3_old = ("In each fold everything the selector uses is refitted on training contexts, and the three seeds of a "
              "context always move together. Only the scoring references came from the full benchmark; recomputing "
              "them from training data gives 79.8 percent.")
    assert a3_old in t
    nf.text = t.replace(a3_old, "In each fold the selector is refitted on the training contexts: its parameters, "
                        "internal scales, rule thresholds and the training fixed policy. The three seeds of a context "
                        "always move together. Decisions are scored with the two fixed benchmark references; "
                        "recomputing those references from the training contexts too gives 79.8 percent instead of "
                        "79.9.")
    s = find(SL[27], "source")
    old = s.text_frame.text
    new = old.replace("Source: manuscript Table 6, §6.7, §6.8, Table 7.", "Source: paper Table 5, §6.7; new runs: "
                      "extended version §6.8, Table 7.")
    assert new != old, old
    source(SL[27], new)
