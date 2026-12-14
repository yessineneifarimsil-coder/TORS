"""Slides 9-17 of the Final Stage deck: matrix, intervals, congestion, divider 2, leave-one-context-out, regret,
zoom, per-vehicle gains, rule R2."""
from fs_common import *   # noqa: F401,F403


def runs_size(shape, pt_map):
    """Resize runs by their current size: pt_map {old_pt: new_pt}."""
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            if r.font.size is not None and r.font.size.pt in pt_map:
                r.font.size = Emu(int(pt_map[r.font.size.pt] * 12700))


def matrix(s):
    header(s, chip="WHERE THE PREFERENCE CHANGES", title="SP wins low, DTT high, the middle is mixed",
           kicker="Policy with the lowest observed cost in each of the 24 contexts (mean over 3 paired seeds)")
    tracker(s, 1)
    for x in s.shapes:
        n = x.name
        if re.fullmatch(r"c\d_\d", n):
            runs_size(x, {10.0: 12.0})
        elif re.fullmatch(r"hs\d", n):
            runs_size(x, {11.0: 12.5})
        elif re.fullmatch(r"hr\d", n):
            runs_size(x, {11.0: 12.0})
        elif n == "sm1":
            runs_size(x, {13.0: 14.0})
    geom(find(s, "lg_box"), left=2.15, top=5.66, width=0.42, height=0.26)
    set_runs(find(s, "lg_t"), [[("dashed frame: SP − DTT margin within 2 standard errors over 3 seeds (not "
                                 "resolved)", 14, NV)]])
    geom(find(s, "lg_t"), left=2.70, top=5.62, width=9.6, height=0.32)
    geom(find(s, "lg_tie"), left=2.15, top=6.06, width=0.42, height=0.09)
    set_runs(find(s, "lg_tie_t"), [[("green bar and “= TECO10”: exact tie, SP and TECO10 take the same routes "
                                     "(6 arterial contexts)", 14, NV)]])
    geom(find(s, "lg_tie_t"), left=2.70, top=5.95, width=9.6, height=0.32)
    c = find(s, "compl")
    geom(c, top=6.36, height=0.42)
    set_runs(c, [[("All three policies win somewhere: the portfolio is complementary.", 19, NV, True)]])
    source(s, "Source: paper Fig. 3b, §6.2, Table 3. Dashed: balanced central at 720 (−0.0195 ± 0.0220) and arterial "
              "central at 1,200 (+0.0488 ± 0.0423). Ties: archived runs.")


def intervals(s):
    header(s, chip="WHERE THE PREFERENCE CHANGES", title="Arterial priority delays the SP–DTT switch",
           kicker="Demand interval where SP − DTT changes sign, per restriction and plan. Only 720, 1,200 and "
                  "1,680 veh/h were tested.")
    tracker(s, 1)
    for x in s.shapes:
        n = x.name
        if re.fullmatch(r"(bal|art)F_r\d", n):
            runs_size(x, {12.5: 14.0})
            geom(x, width=1.24)
        elif re.fullmatch(r"(bal|art)F_tk\d", n):
            runs_size(x, {12.0: 14.0})
        elif re.fullmatch(r"(bal|art)B\d", n):
            runs_size(x, {12.0: 13.0})
        elif n in ("balF_t", "artF_t"):
            runs_size(x, {13.0: 14.0, 18.0: 19.0})
    mm = find(s, "mm")
    set_runs(mm, [[("Mean margin SP − DTT at 1,200 veh/h:   ", 16, NV), ("+0.52", 30, TT, True),
                   (" balanced     ", 16, GR), ("−0.08", 30, AMB, True), (" arterial", 16, GR)],
                  [("Under arterial priority, the observed SP–DTT switch moves to the next demand interval in three of "
                    "four restriction settings. The size of the shift was not measured.", 14.5, NV)],
                  [("Dashed bar: one end of the interval within 2 standard errors.", 12.5, GR)]], anchor="ctr", spc=95)
    source(s, "Source: paper Table 3, Fig. 3a, §6.2 (mean margins +0.5209 balanced vs −0.0763 arterial at 1,200 "
              "veh/h). 480 veh/h is the grid spacing.")


def congestion(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="WHY IT FLIPS", title="Entry delay accounts for 441 of SP’s 555 extra seconds",
           kicker="At 1,680 veh/h, compared with DTT")
    tracker(s, 1)
    X0, K = 2.55, 8.10 / 554.9
    cap = text(s, "chart_cap", X0 + 0.12, 1.86, 9.9, 0.30,
               [[("Journey time, SP minus DTT (s per vehicle), mean over the 8 contexts of each demand level. "
                  "Positive = SP slower.", 12.5, GR)]], anchor="ctr")
    ax = line(s, "zero", X0, 2.16, X0, 5.05, NV, lw=15875)
    text(s, "zero_t", X0 - 0.30, 5.08, 0.6, 0.28, [[("0", 12, GR)]], align="ctr")
    R = [("720", 2.25, 0.0, -17.9), ("1,200", 3.20, 18.1, 102.8), ("1,680", 4.15, 441.2, 554.9)]
    labs, rows = [], {}
    for q, y, ins, tot in R:
        labs.append(text(s, f"rl_{q}", 0.60, y, 1.55, 0.62, [[(f"{q} veh/h", 17, NV, True)]], anchor="ctr",
                         align="r"))
        net = tot - ins
        if tot < 0:
            b1 = shape(s, f"net_{q}", X0 + tot * K, y + 0.06, -tot * K, 0.50, fill=SPc)
            v = text(s, f"v_{q}", X0 + 0.10, y, 3.4, 0.62, [[("−17.9 s  ", 17, NV, True), ("SP faster", 14, GR)]],
                     anchor="ctr")
            rows[q] = [(b1, "fade", 0, 400), (v, "fade", 200, 400)]
            continue
        b1 = text(s, f"net_{q}", X0, y + 0.06, net * K, 0.50,
                  [[(f"in network +{net:.1f} s" if net * K > 1.6 else "", 13, "FFFFFF", True)]], align="ctr",
                  anchor="ctr", fill=TR)
        b2 = text(s, f"ins_{q}", X0 + net * K, y + 0.06, ins * K, 0.50,
                  [[("waiting to enter +441.2 s" if ins > 100 else "", 15, "FFFFFF", True)]], align="ctr",
                  anchor="ctr", fill=RD)
        v = text(s, f"v_{q}", X0 + tot * K + 0.10, y, 1.6, 0.62, [[(f"+{tot:.1f} s", 18, NV, True)]], anchor="ctr")
        rows[q] = [b1, b2, v]
    lg = text(s, "lg", X0, 5.08, 6.0, 0.30, [[("■ ", 14, TR, True), ("time in the network   ", 13, GR),
                                             ("■ ", 14, RD, True), ("waiting to enter the network", 13, GR)]],
              anchor="ctr")
    geom(lg, left=X0 + 0.45)
    big = text(s, "big", 6.95, 5.38, 5.78, 1.38, [[("441", 54, RD, True), (" of 555 s", 28, NV, True)],
                                                  [("of SP's extra journey time at 1,680 veh/h is waiting before "
                                                    "entering the network", 14, NV)]], anchor="ctr", spc=88)
    facts = text(s, "facts", 0.60, 5.55, 6.1, 1.20,
                 [[("SP routes are 250–288 m shorter at every level,", 14, NV)],
                  [("but SP's mean speed falls by 52 % from 720 to 1,680 veh/h (DTT: −38 %).", 14, NV)],
                  [("Waiting to enter at 1,680: SP 447.5 s, DTT 6.3 s.", 13, GR)]], anchor="ctr", spc=95)
    source(s, "Source: paper Table 4 (Δjourney −17.9 / +102.8 / +554.9 s; Δinsertion 0.0 / +18.1 / +441.2 s), §6.6 "
              "(speeds), §6.1 (insertion delay). Decomposition, not causal proof.")
    b1, b2, v = rows["1,200"]
    c1, c2, cv = rows["1,680"]
    set_timing(s, [{"auto": True, "stages": [[(ax, "fade", 0, 300), (cap, "fade", 0, 300)]
                                             + [(x, "fade", 0, 300) for x in labs]]},
                   {"stages": [rows["720"] + [(b1, "wipe_l", 0, 500), (b2, "wipe_l", 450, 300), (v, "fade", 600, 300),
                                              (facts, "fade", 300, 400)]]},
                   {"stages": [[(c1, "wipe_l", 0, 500), (lg, "fade", 0, 300)]]},
                   {"stages": [[(c2, "wipe_l", 0, 1100)], [(cv, "fade", 0, 300), (big, "ascend", 0, 500)]]}])


def route_strip(s, active, dark=True):
    """Bottom route on the dividers: three stops; the active one lit. Labels are !!Trk1-3 (Morph -> tracker)."""
    y = 6.28
    xs = [1.30, 3.50, 5.70]
    line(s, "rs_line", xs[0], y, xs[-1], y, DKL, lw=19050)
    for k, x in enumerate(xs, 1):
        on, done = k == active, k < active
        shape(s, f"rs_dot{k}", x - 0.12, y - 0.12, 0.24, 0.24, prst="ellipse", fill=DTc if (on or done) else DK,
              line=DTc if (on or done) else DKL, lw=19050)
        text(s, f"!!Trk{k}", x - 0.95, y + 0.16, 1.90, 0.34, [[(TRK[k - 1][0], 14 if on else 13,
                                                               "FFFFFF" if on else ICE, on)]], anchor="ctr", align="ctr")


def divider(s, num, title, sub, active):
    set_runs(find(s, "!!Chip"), [[(num, 96, "5FC4D3", True)]])
    set_runs(find(s, "!!Title"), [[(title, 36, "FFFFFF", True)]])
    set_runs(find(s, "!!Kicker"), [[(sub, 17, ICE)]])
    geom(find(s, "!!Kicker"), top=5.05, height=1.00)
    route_strip(s, active)


def loco(s):
    for n in ("!!Protocol", "test_cell"):
        remove(find(s, n))
    header(s, chip="PROTOCOL 1 · ONE CONTEXT OUT", title="Train on 23 contexts, test on the 24th",
           kicker="The selector is fitted on 23 contexts. The held-out decision is scored using fixed benchmark "
                  "references.")
    tracker(s, 2)
    for x in s.shapes:
        if re.fullmatch(r"cell\d_\d", x.name):
            code = x.text_frame.text.strip()
            on = code == "D009"          # the context that will be held out: identifiable before the click
            set_runs(x, [[(code, 13 if on else 12, NV if on else GR, True)],
                         [("• • •", 12 if on else 11, RD if on else MU, True)]], align="ctr", anchor="ctr", spc=90)
            if on:
                sp = x._element.find(P + "spPr")
                for ln in sp.findall(A + "ln"):
                    sp.remove(ln)
                ln = parse_xml(f'<a:ln xmlns:a="{NS["a"]}" w="19050"><a:solidFill><a:srgbClr val="{RD}"/>'
                               f'</a:solidFill></a:ln>')
                fill = [c for c in sp if c.tag in (A + "solidFill", A + "noFill", A + "gradFill")]
                (fill[0].addnext(ln) if fill else sp.find(A + "prstGeom").addnext(ln))
        elif re.fullmatch(r"hs\d", x.name):
            runs_size(x, {11.0: 12.5})
        elif re.fullmatch(r"hr\d", x.name):
            runs_size(x, {11.0: 12.0})
    cell = find(s, "cell1_0")
    hole = shape(s, "hole", 2.15, 3.82, 1.02, 0.80, prst="roundRect", line=RD, lw=19050, dash="dash", adj=10000)
    frame = shape(s, "test_frame", 11.25 - 0.06, 3.82 - 0.06, 1.14, 0.92, prst="roundRect", line=RD, lw=28575,
                  adj=10000)
    fl = find(s, "fitlab")
    set_runs(fl, [[("train on", 14, GR)], [("23 contexts", 17, NV, True)]], spc=95)
    geom(fl, left=11.15, top=2.78, width=1.70, height=0.80)
    ch = find(s, "chlab")
    set_runs(ch, [[("test context: D009", 15, RD, True)], [("its 3 seeds together", 13, GR)]], spc=95)
    geom(ch, left=10.95, top=4.80, width=1.85, height=0.70)
    rep = find(s, "rep")
    set_runs(rep, [[("Every context takes its turn as the test case: ", 17, NV, True),
                    ("24 folds, the selector refitted in each.", 17, GR)]])
    geom(rep, top=5.78, height=0.45)
    # the moving cell goes on top of the grid
    el = cell._element
    el.getparent().remove(el)
    s.shapes._spTree.append(el)
    source(s, "Source: paper §4.4, §4.6, Table 5 (leave-one-context-out, 24 folds). Leakage checks: backup A3.")
    pts = [(0, 0), (2.3, -0.42), (4.55, -0.58), (6.8, -0.42), (9.10, 0)]
    set_timing(s, [{"stages": [[(cell, ("path", pts), 0, 1100), (hole, "fade", 150, 400)],
                               [(frame, "fade", 0, 350), (ch, "fade", 0, 350), (rep, "fade", 250, 400)]]}])


def ticks(s, tag, x0, scale, vals, y, labels, dark=False, unit=None):
    col = ICE if dark else GR
    out = [line(s, f"{tag}_base", x0, y, x0 + scale * vals[-1], y, DKL if dark else "C3CBD8", lw=9525)]
    for v, lab in zip(vals, labels):
        x = x0 + v * scale
        out.append(line(s, f"{tag}_tk{lab}", x, y, x, y + 0.07, DKL if dark else "C3CBD8", lw=9525))
        out.append(text(s, f"{tag}_tl{lab}", x - 0.40, y + 0.07, 0.80, 0.26, [[(lab, 12, col)]], align="ctr"))
    if unit:
        out.append(text(s, f"{tag}_unit", x0 + scale * vals[-1] + 0.45, y - 0.02, 1.4, 0.30, [[(unit, 12, col)]]))
    return out


def regret(s):
    header(s, chip="WHAT EACH CHOICE COSTS", title="The fixed policy you pick matters most",
           kicker="Mean decision regret over the 24 contexts (cost units). Zero = the lowest-cost policy in every "
                  "context.")
    tracker(s, 2)
    kill(s, "zoom_lab")
    for x in s.shapes:
        if re.fullmatch(r"rb\d_[lv]|!!(lab|val)\w+", x.name):
            for p in x.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Emu(int(15 * 12700))
    geom(find(s, "!!axis"), height=3.88)
    ticks(s, "ax", 3.00, 6.37 / 0.31825, [0, 0.1, 0.2, 0.3], 5.86, ["0", "0.1", "0.2", "0.3"], unit="cost units")
    zl = text(s, "!!ZoomLab", 4.95, 5.36, 3.2, 0.30, [[("Zoom on fixed DTT and the selector", 13, TT, True)]],
              anchor="ctr")
    clone_anim(s, find(s, "!!ZoomFrame"), zl)
    g = find(s, "gap")
    geom(g, left=8.25, width=4.48)
    runs_size(g, {11.0: 13.0, 12.0: 13.0, 10.0: 12.0})
    source(s, "Source: paper §6.4: fixed SP 0.31825, fixed TECO10 0.20757, fixed DTT 0.03018, tree 0.00606; "
              "0.31825 − 0.03018 = 0.28807 = 9.5 × 0.03018.")


def zoom(s):
    header(s, chip="WHAT SWITCHING SAVES", title="79.9 % of fixed DTT's regret avoided",
           kicker="Leave-one-context-out: each context is chosen for without being seen.", dark=True)
    tracker(s, 2, dark=True)
    kill(s, "zoom_lab")
    fr = find(s, "!!ZoomFrame")
    geom(fr, top=2.05, height=2.78)
    ticks(s, "zx", 2.75, 4.10 / 0.03018, [0, 0.01, 0.02, 0.03], 4.36, ["0", "0.01", "0.02", "0.03"], dark=True)
    text(s, "!!ZoomLab", 0.55, 1.80, 4.5, 0.26, [[("Zoom on fixed DTT and the selector", 13, "5FC4D3", True)]],
         anchor="ctr")
    geom(find(s, "brk"), top=5.00)
    geom(find(s, "brk_t"), top=5.02)
    b2 = find(s, "big2")
    set_runs(b2, [[("21 of 24", 22, "FFFFFF", True), ("  lowest-cost choices, ties included", 14, ICE)]],
             anchor="ctr")
    source(s, "Source: paper §6.4, Eq. (2), Table 5, Fig. 4b. The denominator 0.03018 is fixed DTT's mean regret, "
              "the whole decision headroom.", dark=True)


def per_vehicle(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="WHAT IT MEANS PER VEHICLE", title="13 seconds and 31 grams per vehicle",
           kicker="Measured vehicles of the primary flow, mean over the 24 contexts, each chosen for without being "
                  "seen.")
    tracker(s, 2)
    text(s, "!!barTree", 0.60, 2.00, 1.55, 0.46, [[("Selector", 16, "FFFFFF", True)]], align="ctr", anchor="ctr",
         fill=TR, prst="roundRect", adj=50000)
    text(s, "vs", 2.22, 2.00, 1.05, 0.46, [[("versus", 16, GR)]], align="ctr", anchor="ctr")
    text(s, "!!barDTT", 3.32, 2.00, 1.70, 0.46, [[("fixed DTT", 16, "FFFFFF", True)]], align="ctr", anchor="ctr",
         fill=DTc, prst="roundRect", adj=50000)
    P_ = []
    for k, (x, big, unit, what, ba, pct) in enumerate(
            ((0.60, "13", " seconds", "less journey time per vehicle", "fixed DTT 425.2 s  →  selector 412.2 s",
              "−3.06 %"),
             (6.78, "31", " grams", "less tailpipe CO₂ per vehicle", "fixed DTT 1,145.4 g  →  selector 1,114.6 g",
              "−2.68 %"))):
        bg = shape(s, f"pv{k}_bg", x, 2.70, 5.95, 3.15, prst="roundRect", fill=PN, adj=6000)
        n = text(s, f"pv{k}_big", x + 0.35, 2.82, 5.3, 1.25, [[(big, 80, NV, True), (unit, 36, NV, True)]],
                 anchor="b")
        w = text(s, f"pv{k}_what", x + 0.35, 4.10, 5.3, 0.42, [[(what, 20, NV)]], anchor="ctr")
        b = text(s, f"pv{k}_ba", x + 0.35, 4.62, 5.3, 0.38, [[(ba, 16, GR)]], anchor="ctr")
        c = text(s, f"pv{k}_pct", x + 0.35, 5.14, 1.35, 0.44, [[(pct, 16, TT, True)]], align="ctr", anchor="ctr",
                 fill="E3F2F4", prst="roundRect", adj=50000)
        P_.append([(bg, "fade", 0, 400), (n, "ascend", 100, 500), (w, "fade", 300, 400), (b, "fade", 450, 400),
                   (c, "fade", 600, 400)])
    bot = text(s, "modest", 0.60, 6.05, 12.13, 0.70,
               [[("Real but modest: fixed DTT is already a strong choice. ", 15, NV, True),
                 ("Two physical gains; the 79.9 % is a share of decision regret, not of time or CO₂.", 15, GR)]],
               anchor="ctr")
    source(s, "Source: paper §6.4: 412.17 s and 1,114.64 g vs 425.17 s and 1,145.36 g (−13.00 s, −30.71 g).")
    set_timing(s, [{"stages": [P_[0]]}, {"stages": [P_[1] + [(bot, "fade", 700, 400)]]}])
    set_morph(s, 1000)


def rule(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="THE SIMPLE RULE", title="One threshold per plan matches the tree",
           kicker="Across the 24 original contexts. Rule R2: SP at or below the plan's demand threshold, DTT above.")
    tracker(s, 2)
    yb, ya = 2.42, 3.62
    bal = rail(s, "rb", yb, 960, "Balanced plan", "green 26 s / 26 s")
    tb = threshold(s, "rb", yb - 0.10, yb + 0.62, 960, "960 veh/h")
    art = rail(s, "ra", ya, 1440, "Arterial priority", "green 36 s / 16 s")
    ta = threshold(s, "ra", ya - 0.10, ya + 0.62, 1440, "1,440 veh/h")
    dots = []
    for tag, y in (("rb", yb), ("ra", ya)):
        for q in (720, 1200, 1680):
            dx = 0.07 if q == 720 else (-0.07 if q == 1680 else 0)
            dots.append(shape(s, f"{tag}_d{q}", qx(q) - 0.07 + dx, y + 0.19, 0.14, 0.14, prst="ellipse",
                              fill="FFFFFF", line=NV, lw=9525))
    ax = []
    for q in (720, 1200, 1680):
        ax.append(text(s, f"axq{q}", qx(q) - 0.6, ya + 0.62, 1.2, 0.30, [[(f"{q:,}", 14, NV, True)]], align="ctr"))
    ax.append(text(s, "axlab", RX0, ya + 0.92, 9.1, 0.30, [[("demand on the primary flow (veh/h)   ·   white dots: "
                                                             "the three tested levels", 12.5, GR)]], align="ctr"))
    note = text(s, "fitnote", 0.60, 4.95, 12.13, 0.34,
                [[("Two thresholds in total, fitted parameters of R2; the observed switches are intervals between "
                   "tested levels (slide 10).", 13.5, GR)]], anchor="ctr")
    v = text(s, "verdict", 0.60, 5.42, 12.13, 1.36,
             [[("Same mean regret as the depth-3 tree: ", 22, "FFFFFF", True), ("0.00606", 26, "5FC4D3", True),
               ("   (fixed DTT 0.03018)", 16, ICE)],
              [("R2 and the tree reach the same cost in every context, and the lowest cost in the same 21 of 24.",
                15.5, "FFFFFF")]], anchor="ctr", fill=NV, prst="roundRect", ins=0.25, adj=8000, spc=95)
    source(s, "Source: paper Table 5, §6.7 (R2 and R4: mean 0.00606, max 0.11545, 21/24). R1, R3 and tree depths: "
              "backup A4.")
    art_all = [x for x in art] + list(ta) + [d for d in dots if d.name.startswith("ra_")] + ax
    set_timing(s, [{"stages": [[(x, "fade", 0, 450) for x in art_all]]},
                   {"stages": [[(note, "fade", 0, 350), (v, "ascend", 150, 500)]]}])
