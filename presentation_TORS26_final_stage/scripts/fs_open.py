"""Slides 1-8 of the Final Stage deck: cover, outline, operator, signal flip A/B, decision + literature, benchmark,
score."""
from fs_common import *   # noqa: F401,F403
import fs_common as C

ASSETS = "/home/user/TORS/presentation_TORS26_redesign/source/assets"


def cover(s):
    for x in list(s.shapes):
        if x.name not in ("hero", "overlay") and not x.name.startswith("Slide Number"):
            remove(x)
    t = s._element.find(P + "timing")
    if t is not None:
        s._element.remove(t)
    band = shape(s, "logo_band", 0, 0, 13.333, 1.22, fill="FFFFFF")
    line(s, "logo_rule", 0, 1.22, 13.333, 1.22, LN, lw=12700)
    # optical balance: the tall shield is taller, the wide Eiffel/COSYS block lower
    L = [("logo_sfax", "logo_sfax.png", 0.94), ("logo_isgi", "logo_isgi.png", 0.72),
         ("logo_olid", "logo_olid.png", 0.82), ("logo_eiffel", "logo_eiffel.png", 0.70)]
    from PIL import Image
    ws = []
    for nm, f, h in L:
        im = Image.open(os.path.join(ASSETS, f))
        ws.append(h * im.width / im.height)
    gap = (12.13 - sum(ws)) / 3
    x = 0.60
    for (nm, f, h), w in zip(L, ws):
        p = s.shapes.add_picture(os.path.join(ASSETS, f), Emu(round(x * E)), Emu(round((0.61 - h / 2) * E)),
                                 Emu(round(w * E)), Emu(round(h * E)))
        p.name = nm
        p._element.nvPicPr.cNvPr.set("descr", {"logo_sfax": "University of Sfax logo",
                                               "logo_isgi": "ISGI Sfax logo", "logo_olid": "OLID Lab logo",
                                               "logo_eiffel": "Université Gustave Eiffel, COSYS department logo"}[nm])
        x += w + gap
    text(s, "event", 0.70, 1.62, 6.0, 0.32, [[("IC_TORS’26", 13, "5FC4D3", True)]])
    # official title (IC_TORS'26 programme, submission 769337) on two typographic levels, broken after "Policies:"
    assert fits("Regime-Dependent Selection of", 38, 7.35)
    sh_t = text(s, "cover_title", 0.70, 1.94, 7.45, 1.30, [[("Regime-Dependent Selection of Urban Routing Policies:",
                                                                38, "FFFFFF", True)]], spc=88)
    text(s, "cover_sub", 0.70, 3.30, 7.45, 0.86,
         [[("Decision Value and Generalisation Limits", 24, "D6E4F0")], [("in a Signalised Network", 24, "D6E4F0")]],
         spc=92)
    text(s, "credit_presenter", 0.70, 4.40, 7.6, 0.55,
         [[("Presented by ", 17, ICE), ("Mohamed Yassine Neifar", 28, "FFFFFF", True)]], anchor="b")
    line(s, "credit_rule", 0.70, 5.10, 3.40, 5.10, "5FC4D3", lw=19050)
    text(s, "credit_sup", 0.70, 5.26, 7.0, 0.36, [[("Thesis supervisor: ", 16, ICE), ("Ahmed Frikha", 17, "FFFFFF", True)]])
    text(s, "credit_cosup", 0.70, 5.66, 7.0, 0.36,
         [[("Thesis co-supervisor: ", 16, ICE), ("Nadir Farhi", 17, "FFFFFF", True)]])
    return sh_t


def route_stop(s, k, x, y, label, question, name_lab):
    """One stop of the outline route: cross street, signal head, numbered junction, label and question."""
    cross = shape(s, f"st{k}_cross", x - 0.17, y - 0.82, 0.34, 1.64, fill="1E2B45")
    sig = shape(s, f"st{k}_sig", x + 0.30, y - 1.05, 0.22, 0.58, prst="roundRect", fill="0A111F", line=DKL, lw=9525,
                adj=30000)
    lights = [shape(s, f"st{k}_l{j}", x + 0.355, y - 1.05 + yy, 0.11, 0.11, prst="ellipse", fill=col)
              for j, (col, yy) in enumerate((("5A2630", 0.08), ("5A4A20", 0.23), ("2BD46F", 0.38)))]
    j = text(s, f"st{k}_j", x - 0.37, y - 0.37, 0.74, 0.74, [[(f"0{k}", 18, "FFFFFF", True)]], align="ctr",
             anchor="ctr", fill=DK, line=DTc, prst="ellipse", lw=28575)
    lab = text(s, name_lab, x - 1.55, y + 0.95, 3.10, 0.40, [[(label, 19, "5FC4D3", True)]], align="ctr")
    q = text(s, f"st{k}_q", x - 1.60, y + 1.40, 3.20, 1.10, [[(question, 19, "FFFFFF")]], align="ctr", spc=95)
    return [cross, sig] + lights + [j, lab, q]


def outline(s):
    wipe(s, keep=("!!Chip", "!!Title"))
    header(s, chip="OUTLINE", title="Three questions along one route", dark=True)
    y = 3.25
    road = shape(s, "road", 0.95, y - 0.18, 11.45, 0.36, fill="1E2B45")
    lane = line(s, "lane", 1.30, y, 12.05, y, "5B6B85", lw=19050, dash="dash")
    O = text(s, "!!net_38", 0.62, y - 0.31, 0.62, 0.62, [[("O", 18, "FFFFFF", True)]], align="ctr", anchor="ctr",
             fill=DTc, prst="ellipse", line=None)
    D = text(s, "!!net_39", 12.10, y - 0.31, 0.62, 0.62, [[("D", 18, "FFFFFF", True)]], align="ctr", anchor="ctr",
             fill=DTc, prst="ellipse", line=None)
    stops = []
    Q = [("Policy choice", "When does the preferred routing policy change?"),
         ("Decision value", "What do we gain by switching?"),
         ("Validation", "Does the rule hold at new demand levels?")]
    for k, (lab, q) in enumerate(Q, 1):
        stops.append(route_stop(s, k, 0.95 + k * 11.45 / 4, y, lab, q, f"!!Trk{k}"))
    note = text(s, "ol_note", 0.60, 6.30, 12.13, 0.34, [[("One synthetic signalised network  ·  432 paired SUMO "
                                                           "simulations, plus 144 for validation", 13, MU)]],
                align="ctr")
    # all on screen at once: the route reads in ten seconds; a short self-build draws the road first
    g = [[(road, "wipe_l", 0, 600), (lane, "wipe_l", 0, 600), (O, "fade", 0, 400), (D, "fade", 400, 400)]]
    for k, st in enumerate(stops):
        g.append([(x, "fade", 0, 350) for x in st[:6]] + [(st[6], "ascend", 120, 450), (st[7], "ascend", 200, 450)]
                 + ([(note, "fade", 300, 400)] if k == 2 else []))
    set_timing(s, [{"auto": True, "stages": g}])


def operator(s):
    for n in ("stat0", "stat1", "stat2", "oneroute", "netlegend", "card0", "card1", "card2", "cardpill0", "cardpill1",
              "cardpill2"):
        x = find(s, n)
        if x is not None:
            remove(x)
    header(s, chip="THE OPERATOR'S QUESTION", title="Which routing policy should we run?",
           kicker="Before traffic starts, the operator switches on one policy for the primary flow from O to D.")
    tracker(s, 1)
    for k in range(3):
        x = find(s, f"netlab{k}")
        x.name = f"!!netlab{k}"
        r = x.text_frame.paragraphs[0].runs
        for rr in r:
            rr.font.size = Emu(12 * 12700)
    text(s, "netlegend", 0.62, 5.42, 7.0, 0.28, [[("dashed: north–south cross traffic   ·   pink: candidate "
                                                   "restriction sites", 12, GR)]])
    cards = []
    CARDS = [("SP", "!!PillSP", "Shortest path", "minimum static route length"),
             ("DTT", "!!PillDTT", "Dynamic travel time", "minimum travel time on the last completed 60 s interval"),
             ("TECO10", "!!PillTECO", "Time-constrained eco-routing",
              "minimum estimated CO₂ among routes within 10 % of the fastest estimated time")]
    for k, (p, nm, t1, t2) in enumerate(CARDS):
        y = 2.05 + k * 1.12
        bg = shape(s, f"card{k}_bg", 7.85, y, 4.88, 1.00, prst="roundRect", fill=PN, adj=12000)
        pl = pill(s, nm, 8.05, y + 0.30, 1.25, 0.40, p, POL[p], pt=15)
        tx = text(s, f"card{k}_t", 9.50, y + 0.10, 3.15, 0.84, [[(t1, 16, NV, True)], [(t2, 12.5, GR)]], anchor="ctr",
                  spc=90)
        cards.append([(bg, "fade", 0, 350), (pl, "fade", 0, 350), (tx, "fade", 80, 350)])
    # why the policy matters: distance, stops and waiting -> time, energy, emissions; measured: time and CO2
    band = shape(s, "why_bg", 0.60, 5.78, 12.13, 1.02, prst="roundRect", fill=PN, adj=10000)
    hd = text(s, "why_h", 0.85, 5.86, 6.0, 0.26, [[("WHY THE ROUTE MATTERS", 11, TT, True)]])
    x, y, h = 0.85, 6.20, 0.42
    chips = []
    for lab, on in (("Distance", 0), ("Stops at signals", 0), ("Waiting in queues", 0), ("→", 2), ("Travel time", 1),
                    ("Energy use", 0), ("Emissions", 1)):
        if on == 2:
            chips.append(text(s, "why_arrow", x, y, 0.45, h, [[("→", 22, MU, True)]], align="ctr", anchor="ctr"))
            x += 0.55
            continue
        w = tw(lab, 14, False) + 0.34
        chips.append(text(s, f"why_{lab.split()[0].lower()}", x, y, w, h, [[(lab, 14, "FFFFFF" if on else NV, bool(on))]],
                          align="ctr", anchor="ctr", fill=NV if on else "FFFFFF", line=NV if on else "C3CBD8",
                          prst="roundRect", lw=9525, adj=50000))
        x += w + 0.10
    meas = text(s, "why_meas", x + 0.15, 5.98, 12.60 - x - 0.15, 0.72,
                [[("measured here:", 12.5, GR)], [("journey time and tailpipe CO₂", 13.5, NV, True)]], anchor="ctr",
                spc=92)
    source(s, "Source: paper §4.1, §4.2, Table 1, Table 2, Fig. 1. One route per vehicle at departure; no en-route "
              "rerouting.")
    set_timing(s, [{"stages": [cards[0], cards[1], cards[2]]},
                   {"stages": [[(band, "fade", 0, 400), (hd, "fade", 0, 400)] + [(c, "fade", 60 * i, 350)
                                                                                for i, c in enumerate(chips)]
                               + [(meas, "fade", 500, 400)]]}])


# ------------------------------------------------------------------ the signal flip (the opening sequence)
FLIP = {"A": dict(plan="Balanced plan", ew=26, ns=26, cost={"SP": 1.3152, "TECO10": 0.9911, "DTT": 0.8957},
                  best=("DTT",), margin=[("SP − DTT = +0.42", 16, NV, True), ("   DTT has the lowest cost", 14, GR)]),
        "B": dict(plan="Arterial priority", ew=36, ns=16, cost={"SP": 0.5999, "TECO10": 0.5999, "DTT": 0.6954},
                  best=("SP", "TECO10"), margin=[("SP − DTT = −0.10", 16, NV, True),
                                                 ("   SP = TECO10 exactly", 14, GRN_T, True)])}
ROWS = {"SP": 3.02, "TECO10": 3.60, "DTT": 4.36}
BX0, BSC = 9.40, 2.30 / 1.3152


def network_copy(src, dst, restricted="lower"):
    """Deep-copy the 40 network shapes and the corridor labels of the operator slide; highlight the restricted
    corridor (navy) and its restriction site (pink); the other corridors and sites recede."""
    LOWER = {"!!net_12", "!!net_20", "!!net_21", "!!net_22", "!!net_13"}
    CORR = {f"!!net_{k}" for k in range(8, 23)} - LOWER
    out = {}
    for x in src.shapes:
        if not (x.name.startswith("!!net_") or x.name.startswith("!!netlab")):
            continue
        el = copy.deepcopy(x._element)
        el.xpath("./*[1]/p:cNvPr")[0].set("id", str(next_id(dst)))
        dst.shapes._spTree.append(el)
        nm = x.name
        for ln in el.iter(A + "ln"):
            col = ln.find(A + "solidFill/" + A + "srgbClr")
            if nm in LOWER:
                ln.set("w", "63500"); col is not None and col.set("val", NV)
            elif nm in CORR:
                ln.set("w", "22225"); col is not None and col.set("val", "C3CBD8")
            elif nm in ("!!net_23", "!!net_24"):
                ln.set("w", "22225"); col is not None and col.set("val", "E3E7EE")
            elif nm == "!!net_25":
                ln.set("w", "101600")
        out[nm] = el
    for x in dst.shapes:
        if x.name in ("!!netlab0", "!!netlab1"):
            set_runs(x, [[(x.text_frame.text.split("  ")[0], 12, MU)]])
        if x.name == "!!netlab2":
            set_runs(x, [[("lower corridor restricted", 15, RD, True)]])
            geom(x, left=3.10, top=5.05, width=3.4, height=0.32)
    return out


def flip(s, src, v):
    F = FLIP[v]
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="ONE CONTEXT, TWO SIGNAL PLANS", title="Same traffic, different green split",
           kicker="1,200 veh/h on the primary flow  ·  lower corridor restricted  ·  lowest observed cost, 3 paired seeds")
    tracker(s, 1)
    network_copy(src, s)
    dem = text(s, "demand_lab", 0.20, 2.98, 1.65, 0.40, [[("1,200 veh/h", 15, "FFFFFF", True)]], align="ctr",
               anchor="ctr", fill=NV, prst="roundRect", adj=50000)
    # green split: the one variable that changes
    plan = text(s, "!!PlanName", 0.62, 5.55, 2.6, 0.38, [[(F["plan"], 18, NV, True)]], anchor="ctr")
    text(s, "split_desc", 3.05, 5.58, 4.4, 0.34, [[("green split, 60 s cycle, all 12 signals", 13, GR)]],
         anchor="ctr")
    x0, k = 0.62, 0.105
    ew = text(s, "!!SplitEW", x0, 6.02, F["ew"] * k, 0.50, [[(f"east–west {F['ew']} s", 15, "FFFFFF", True)]],
              align="ctr", anchor="ctr", fill=NV)
    ns = text(s, "!!SplitNS", x0 + F["ew"] * k, 6.02, F["ns"] * k, 0.50,
              [[(f"north–south {F['ns']} s", 13 if F["ns"] < 20 else 15, NV, True)]], align="ctr", anchor="ctr",
              fill="C3CBD8")
    lost = text(s, "!!SplitLost", x0 + 52 * k, 6.02, 8 * k, 0.50, [[("8 s", 11, MU2)]], align="ctr", anchor="ctr",
                fill=LN)
    # result panel
    shape(s, "res_bg", 7.85, 2.05, 4.88, 3.45, prst="roundRect", fill=PN, adj=6000)
    text(s, "res_h", 8.05, 2.15, 4.5, 0.62, [[("Lowest observed cost", 16, NV, True)],
                                             [("cost units, lower is better", 12, GR)]], spc=95)
    bars = []
    for p in ("SP", "TECO10", "DTT"):
        y = ROWS[p]
        pill(s, {"SP": "!!PillSP", "DTT": "!!PillDTT", "TECO10": "!!PillTECO"}[p], 8.05, y, 1.25, 0.46, p, POL[p],
             pt=15)
        c = F["cost"][p]
        b = shape(s, f"!!Bar{p}", BX0, y + 0.05, c * BSC, 0.36, fill=POL[p])
        val = text(s, f"!!Val{p}", BX0 + c * BSC + 0.08, y, 0.9, 0.46, [[(f"{c:.2f}", 18, NV, True)]], anchor="ctr")
        bars.append((b, val))
    lo = min(ROWS[p] for p in F["best"]) - 0.08
    hi = max(ROWS[p] for p in F["best"]) + 0.54
    best = shape(s, "!!Best", 7.97, lo, 4.66, hi - lo, prst="roundRect", line=NV, lw=28575, adj=12000)
    tag = text(s, "!!BestTag", 11.10, lo - 0.17, 1.45, 0.32,
               [[("lowest cost" if v == "A" else "lowest cost, tied", 11.5, "FFFFFF", True)]], align="ctr",
               anchor="ctr", fill=NV, prst="roundRect", adj=50000)
    mg = text(s, "!!Margin", 8.05, 4.98, 4.6, 0.40, [F["margin"]], anchor="ctr")
    q = None
    if v == "B":
        q = text(s, "question", 7.85, 5.66, 4.88, 0.98, [[("If the same traffic needs a different policy, when "
                                                           "should we switch?", 18, "FFFFFF", True)]], anchor="ctr",
                 fill=NV, prst="roundRect", ins=0.18, adj=10000, spc=95)
    source(s, "Source: paper Table 3 (contexts D015, D016: SP − DTT = +0.4196 ± 0.0334 and −0.0954 ± 0.0129); "
              "SP = TECO10 in every seed (archived runs). Cost: slide 8.")
    if v == "A":   # the setting first, then its result
        set_timing(s, [{"stages": [[(b, "wipe_l", 0, 600) for b, _ in bars] + [(vv, "fade", 450, 300) for _, vv in bars]
                                   + [(best, "fade", 700, 350), (tag, "fade", 700, 350), (mg, "fade", 800, 350)]]}])
    else:
        set_timing(s, [{"stages": [[(q, "ascend", 0, 600)]]}])
    set_morph(s, 1200 if v == "B" else 1000)
    return s


def decision(s):
    header(s, chip="THE DECISION", title="Choose a policy before traffic starts",
           kicker="Level 1, evaluated here: the selector maps what is known in advance to one policy. Level 2: that "
                  "policy assigns routes, unchanged.")
    tracker(s, 1)
    remove(find(s, "rice"))
    find(s, "B_p2").name = "!!PillTECO"
    dy = -0.12
    for x in s.shapes:
        if x.name[:2] in ("A_", "B_", "C_") or x.name.startswith("!!Pill"):
            geom(x, top=x.top / E + dy)
    for n, pt in (("A_h", 12), ("B_h", 12), ("C_h", 12), ("A_list", 16), ("A_note", 12.5), ("B_t", 20), ("C_t", 20),
                  ("B_d", 14), ("C_d", 14)):
        set_size(find(s, n), pt)
    for n in ("!!PillSP", "!!PillDTT", "!!PillTECO"):
        set_size(find(s, n), 13)
        geom(find(s, n), top=4.40)
    bd = find(s, "B_d")
    set_runs(bd, [[("one policy for the whole episode", 13, "C9D6E3")]])
    geom(bd, top=3.20, height=0.32)
    assert fits("→ Choose the lowest predicted cost", 14, 3.15) and fits("Predict time and CO₂ for each policy", 14,
                                                                          3.15, bold=False)
    flow = text(s, "sel_flow", 5.25, 3.56, 3.20, 0.74,
                [[("Predict time and CO₂ for each policy", 14, ICE)],
                 [("→ Choose the lowest predicted cost", 14, "FFFFFF", True)]], spc=100)
    lit = shape(s, "lit_bg", 0.60, 5.30, 5.95, 1.48, prst="roundRect", fill=PN, adj=8000)
    lit_t = text(s, "lit_t", 0.85, 5.40, 5.5, 1.30,
                 [[("PREVIOUS STUDIES", 11, TT, True)],
                  [("Routing performance depends on traffic conditions (Falek et al., 2021) and on signal control "
                    "(Xie et al., 2014).", 15, NV)]], anchor="ctr", spc=95)
    us = shape(s, "us_bg", 6.78, 5.30, 5.95, 1.48, prst="roundRect", fill=NV, adj=8000)
    us_t = text(s, "us_t", 7.03, 5.40, 5.5, 1.30,
                [[("THIS STUDY", 11, "5FC4D3", True)],
                 [("Can the operator choose the policy from what is known before traffic starts, and what does that "
                   "save compared with one policy everywhere?", 15, "FFFFFF")]], anchor="ctr", spc=95)
    source(s, "Source: paper §1, §2.1, §3.1, §4.5. Falek et al. (2021) J. Intell. Transp. Syst., doi:10.1080/15472450.2020."
              "1732205; Xie et al. (2014) Transp. Res. Rec. 2466; Rice (1976).")
    g1 = [(find(s, n), "fade", 0, 400) for n in ("B_arrow",)] + \
         [(find(s, n), "fade", 250, 400) for n in ("C_arrow", "C_bg", "C_h", "C_t", "C_d")]
    set_timing(s, [{"auto": True, "stages": [[(flow, "ascend", 900, 600)]]},
                   {"stages": [g1]}, {"stages": [[(lit, "fade", 0, 400), (lit_t, "fade", 0, 400)],
                                                [(us, "fade", 0, 400), (us_t, "fade", 0, 400)]]}])
    set_morph(s, 900)


def benchmark(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="THE BENCHMARK", title="24 contexts, 432 paired simulations",
           kicker="A full factorial on one fixed network. Every context is one decision.")
    tracker(s, 1)
    COLS = [0.60, 3.70, 6.80, 9.90]
    W = 2.75

    def block(name, x, y, num, lab, sub, numc=NV, h=1.12, npt=40):
        return text(s, name, x, y, W, h, [[(num, npt, numc, True)], [(lab, 15, NV, True)], [(sub, 12, GR)]], spc=88)

    def op(name, x, y, sym):
        return text(s, name, x - 0.62, y + 0.02, 0.40, 0.60, [[(sym, 30, MU, True)]], align="ctr")
    ya = 1.98
    rowA = [block("a0", COLS[0], ya, "3", "demand levels", "720 · 1,200 · 1,680 veh/h"),
            block("a1", COLS[1], ya, "4", "restriction settings", "none · upper · central · lower"),
            block("a2", COLS[2], ya, "2", "signal plans", "balanced 26/26 s · arterial 36/16 s"),
            block("a3", COLS[3], ya, "24", "contexts", "decision instances", numc=TT)]
    rowA += [op("ao0", COLS[1], ya, "×"), op("ao1", COLS[2], ya, "×"), op("ao2", COLS[3], ya, "=")]
    yb = 3.22
    rowB = [block("b0", COLS[0], yb, "6", "routing configurations", "3 in the portfolio + 3 checks", npt=34, h=1.02),
            block("b1", COLS[1], yb, "3", "paired seeds", "same traffic for every policy", npt=34, h=1.02),
            block("b2", COLS[2], yb, "18", "runs per context", "6 × 3", numc=TT, npt=34, h=1.02),
            op("bo0", COLS[1], yb, "×"), op("bo1", COLS[2], yb, "=")]
    rule = line(s, "c_rule", 0.60, 4.33, 12.73, 4.33, LN, lw=12700)
    rowC = [text(s, "c_eq", 0.60, 4.42, 12.13, 0.62,
                 [[("24 contexts  ×  18 runs  =  ", 24, NV, True), ("432", 32, TT, True),
                   (" simulations, all completed", 24, NV, True)]], anchor="ctr")]
    pf = shape(s, "pf_bg", 0.60, 5.22, 5.95, 1.56, prst="roundRect", fill=PN, adj=8000)
    text(s, "pf_h", 0.85, 5.32, 3.0, 0.34, [[("Decision portfolio", 16, NV, True)]], anchor="ctr")
    x = 3.30
    for p, nm, w in (("SP", "!!PillSP", 0.85), ("DTT", "!!PillDTT", 0.90), ("TECO10", "!!PillTECO", 1.10)):
        pill(s, nm, x, 5.30, w, 0.40, p, POL[p], pt=13)
        x += w + 0.10
    text(s, "pf_chk", 0.85, 5.82, 5.5, 0.90, [[("Checks only, for complementary analyses:", 13, GR)],
                                              [("TECO05 · TECO15 · ECO", 14, NV, True)]], spc=95)
    sd = shape(s, "sd_bg", 6.78, 5.22, 5.95, 1.56, prst="roundRect", fill=NV, adj=8000)
    sd_t = text(s, "sd_t", 7.03, 5.30, 5.5, 1.42,
                [[("Paired seeds: ", 14, "5FC4D3", True),
                  ("in a context, seed k gives every policy the same traffic realisation.", 14, "FFFFFF")],
                 [("432 simulations, 24 decisions: each context's 18 runs are the evidence for one choice.", 14,
                   "FFFFFF", True)]], anchor="ctr", spc=95)
    source(s, "Source: paper §5.1, §5.2, Tables 1–2. SUMO microscopic simulation.")
    set_timing(s, [{"stages": [[(x, "fade", 120 * i, 400) for i, x in enumerate(rowB)]]},
                   {"stages": [[(rule, "fade", 0, 300)] + [(x, "ascend", 0, 500) for x in rowC],
                               [(sd, "fade", 0, 400), (sd_t, "fade", 0, 400)]]}])
    set_morph(s, 900)


def score(s):
    header(s, chip="THE SCORE", title="Regret: the price of a policy choice",
           kicker="One cost per vehicle: journey time and tailpipe CO₂, equally weighted, each divided by a fixed "
                  "benchmark reference.")
    tracker(s, 1)
    f = find(s, "formula")
    geom(f, top=1.92, height=1.02)
    set_runs(f, [[("cost", 22, TT, True), ("  =  ½ × journey time ÷ 542.844 s   +   ½ × tailpipe CO₂ ÷ 1,263.515 g",
                                          22, NV)],
                 [("lower is better; the references are benchmark means, fixed for every context", 12.5, GR)]],
             anchor="ctr")
    d = text(s, "def", 0.60, 3.08, 12.13, 0.46, [[("Regret is the extra cost of the policy we chose.", 21, NV, True),
                                                  ("   Zero = the best choice for that context.", 16, GR)]],
             anchor="ctr")
    dy = 0.02
    for n in ("wx_h", "wx_c0", "wx_c1", "wx_c2"):
        x = find(s, n)
        geom(x, top=3.66)
        set_size(x, 12.5)
    set_runs(find(s, "wx_h"), [[("Worked example · mean over the 24 contexts", 12.5, GR)]])
    rows = {"r1": (4.02, "Fixed DTT in every context", "the best fixed policy over the benchmark", "425.17 s",
                   "1,145.36 g", "0.845"),
            "r2": (4.74, "Best policy in each context", "chosen in hindsight, context by context", "409.25 s",
                   "1,106.12 g", "0.815")}
    for r, (y, a, a2, b, c, dd) in rows.items():
        geom(find(s, f"{r}_bg"), top=y, height=0.64)
        x = find(s, f"{r}_a")
        geom(x, top=y + 0.04, height=0.58, width=4.3)
        set_runs(x, [[(a, 16, NV, True)], [(a2, 11.5, GR)]], anchor="ctr", spc=90)
        for n, t in (("b", b), ("c", c)):
            z = find(s, f"{r}_{n}")
            geom(z, top=y + 0.04, height=0.56)
            set_runs(z, [[(t, 16, NV)]], anchor="ctr")
        z = find(s, f"{r}_d")
        geom(z, top=y + 0.04, height=0.56)
        set_runs(z, [[(dd, 20, NV, True)]], anchor="ctr")
    g = find(s, "regret")
    geom(g, top=5.52, height=1.20)
    set_runs(g, [[("Regret of fixed DTT  =  0.845 − 0.815  =  ", 26, "FFFFFF", True), ("0.030", 32, "5FC4D3", True)],
                 [("in cost units, averaged over the 24 contexts", 13, ICE)]], anchor="ctr")
    source(s, "Source: paper Eq. (1), §4.3, §4.4. Costs computed from the reported means; the paper gives 0.03018 "
              "for the mean regret of fixed DTT.")
    r1 = [find(s, n) for n in ("r1_bg", "r1_a", "r1_b", "r1_c", "r1_d")]
    r2 = [find(s, n) for n in ("r2_bg", "r2_a", "r2_b", "r2_c", "r2_d")]
    set_timing(s, [{"stages": [[(x, "fade", 0, 400) for x in r1]]}, {"stages": [[(x, "fade", 0, 400) for x in r2]]},
                   {"stages": [[(g, "ascend", 0, 500)]]}])
