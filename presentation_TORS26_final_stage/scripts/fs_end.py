"""Slides 18-24 of the Final Stage deck: divider 3, held-out level (protocol + results), 144 new runs, the 1,320 veh/h
exception, takeaways, thank you."""
import csv
from fs_common import *   # noqa: F401,F403
from fs_mid import runs_size, ticks

TORS = "/home/user/TORS"
CT = {r["context"]: r for r in csv.DictReader(open(f"{TORS}/tors26_extension_intermediate_demand/results/"
                                                       "context_table.csv"))}


def heldout_protocol(s):
    remove(find(s, "!!Protocol"))
    header(s, chip="PROTOCOL 2 · ONE DEMAND LEVEL OUT", title="What if an entire demand level is new?",
           kicker="Train on the 16 contexts of two demand levels, test on the 8 contexts of the third; repeat for each "
                  "level.")
    tracker(s, 3)
    for x in s.shapes:
        if re.fullmatch(r"c\d_\d", x.name):
            runs_size(x, {10.0: 12.0})
        elif re.fullmatch(r"hs\d", x.name):
            runs_size(x, {11.0: 12.5})
        elif re.fullmatch(r"hr\d", x.name):
            runs_size(x, {11.0: 12.0})
    fl = find(s, "fitlab")
    set_runs(fl, [[("train on", 14, GR)], [("16 contexts", 17, NV, True)]], spc=95)
    geom(fl, left=11.15, top=3.25, width=1.70, height=0.80)
    ch = find(s, "chlab")
    set_runs(ch, [[("test on", 14, RD, True)], [("8 unseen contexts", 15, RD, True)]], spc=95)
    geom(ch, left=11.15, top=4.80, width=1.75, height=0.80)
    rep = find(s, "rep")
    set_runs(rep, [[("Unlike protocol 1, the test level never appears in training. ", 17, NV, True),
                    ("Three folds: 720, 1,200, 1,680.", 17, GR)]])
    geom(rep, top=5.80, height=0.45)
    source(s, "Source: paper §4.6, §5.1 (E3), §6.7.")


def heldout_results(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="PROTOCOL 2 · RESULTS", title="Only the unseen 1,680 level hurts the tree",
           kicker="Mean regret per held-out level, cost units, lower is better. Three references on one common scale.")
    tracker(s, 3)
    X0, K = 2.55, 4.55 / 0.60
    band = shape(s, "!!HeldOut1680", 0.50, 2.02, 7.05, 1.50, prst="roundRect", fill=RDL, adj=8000)
    ax = line(s, "ax0", X0, 2.02, X0, 4.98, NV, lw=12700)
    tk = ticks(s, "hx", X0, K, [0, 0.2, 0.4, 0.6], 4.98, ["0", "0.2", "0.4", "0.6"])
    COLS = [("hind", DTc), ("tree", TR), ("train", MU2)]
    G = {"1680": (2.14, [0.0, 0.14856, 0.58020], ["0", "0.149", "0.580"]),
         "mean": (3.66, [0.03018, 0.07649, 0.22359], ["0.030", "0.076", "0.224"])}
    grp = {}
    for g, (y, vals, labs) in G.items():
        items = [text(s, f"gl_{g}", 0.60, y + 0.20, 1.85, 0.80,
                      [[("1,680 held out" if g == "1680" else "Mean of", 16, RD if g == "1680" else NV, True)],
                       [("" if g == "1680" else "the 3 folds", 16, NV, True)]], anchor="ctr", align="r", spc=90)]
        for k, ((nm, col), v, lab) in enumerate(zip(COLS, vals, labs)):
            yy = y + k * 0.42
            inside = v * K > 2.5
            t = lab + ("  ·  TECO10" if (g == "1680" and nm == "train") else "")
            b = text(s, f"b_{g}_{nm}", X0, yy, max(v * K, 0.03), 0.34,
                     [[(t if inside else "", 15, "FFFFFF", True)]], align="r", anchor="ctr", fill=col, ins=0.10)
            items.append(b)
            if not inside:
                items.append(text(s, f"v_{g}_{nm}", X0 + max(v * K, 0.03) + 0.08, yy - 0.03, 2.2, 0.40,
                                  [[(t, 16, NV, True)]], anchor="ctr"))
        grp[g] = items
    lg = text(s, "legend", 0.60, 5.36, 7.0, 0.62,
              [[("■ ", 15, DTc, True), ("fixed DTT, best over all 24 contexts (hindsight)", 13, GR)],
               [("■ ", 15, TR, True), ("tree, fitted on the two other levels   ", 13, GR),
                ("■ ", 15, MU2, True), ("fixed policy chosen on them", 13, GR)]], spc=100)
    # the three folds, compact
    XS, WS = [7.80, 8.95, 10.25, 11.30], [1.10, 1.25, 1.00, 1.43]
    hdr = ["held out", "fixed DTT\n(hindsight)", "tree", "training\nchoice"]
    tb = [text(s, f"th{j}", XS[j], 2.02, WS[j], 0.56, [[(l, 12, GR, True)] for l in hdr[j].split("\n")],
               align="ctr", anchor="b", spc=90) for j in range(4)]
    tb.append(line(s, "th_rule", 7.80, 2.62, 12.73, 2.62, "C3CBD8", lw=9525))
    ROWS_ = [("720", ["0.034", "0.025", "0.034 DTT"], 1), ("1,200", ["0.056", "0.056", "0.056 DTT"], None),
             ("1,680", ["0", "0.149", "0.580 TECO10"], 0), ("mean", ["0.030", "0.076", "0.224"], None)]
    trows = {}
    for i, (lvl, vals, best) in enumerate(ROWS_):
        y = 2.70 + i * 0.50
        cells = []
        if lvl == "1,680":
            cells.append(shape(s, "tr_band", 7.78, y - 0.03, 4.97, 0.46, prst="roundRect", fill=RDL, adj=20000))
        if lvl == "mean":
            cells.append(line(s, "tm_rule", 7.80, y - 0.06, 12.73, y - 0.06, "C3CBD8", lw=9525))
        cells.append(text(s, f"tc_{i}_0", XS[0], y, WS[0], 0.40, [[(lvl, 15, RD if lvl == "1,680" else NV, True)]],
                          align="ctr", anchor="ctr"))
        for j, v in enumerate(vals, 1):
            on = best is not None and j - 1 == best
            cells.append(text(s, f"tc_{i}_{j}", XS[j], y, WS[j], 0.40,
                              [[(v, 15, TT if on else NV, on or lvl == "mean")]], align="ctr", anchor="ctr"))
        trows[lvl] = cells
    tnote = text(s, "tnote", 7.80, 4.75, 4.93, 0.55, [[("At 720 the tree is slightly better than DTT; at 1,200 they "
                                                        "tie.", 13, GR)]], spc=95)
    v = text(s, "verdict", 0.60, 5.98, 12.13, 0.80,
             [[("The tree beats the policy chosen from the training levels: 0.076 vs 0.224. ", 15.5, "FFFFFF", True),
               ("Hindsight DTT is better on average, but it was named knowing the held-out level.", 15.5, ICE)]],
             anchor="ctr", fill=NV, prst="roundRect", ins=0.22, adj=10000, spc=95)
    source(s, "Source: paper §6.7, Fig. 4c (tree; hindsight fixed DTT). Training-chosen policy recomputed per fold "
              "from the archived per-level regrets.")
    auto = [(ax, "fade", 0, 300)] + [(x, "fade", 0, 300) for x in tk] + [(x, "fade", 0, 300) for x in tb] + \
           [(x, "fade", 150, 300) for x in trows["720"] + trows["1,200"]] + [(lg, "fade", 150, 300),
                                                                           (tnote, "fade", 300, 300)]
    c1 = []
    for x in grp["1680"]:
        c1.append((x, "wipe_l" if x.name.startswith("b_") else "fade", 0, 500))
    c1 += [(x, "fade", 300, 300) for x in trows["1,680"]]
    c2 = [(x, "wipe_l" if x.name.startswith("b_") else "fade", 0, 500) for x in grp["mean"]] + \
         [(x, "fade", 300, 300) for x in trows["mean"]] + [(v, "ascend", 600, 500)]
    set_timing(s, [{"auto": True, "stages": [auto]}, {"stages": [c1]}, {"stages": [c2]}])
    set_morph(s, 1000)


def new_runs(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="ADDITIONAL VALIDATION ON THE SAME NETWORK", title="R2 wins more often; the tree loses less",
           kicker="Selectors frozen on the 24 original contexts, then scored on 16 new contexts at two new demands.")
    tracker(s, 3)
    shape(s, "camp_bg", 0.60, 2.02, 3.95, 4.76, prst="roundRect", fill=PN, adj=5000)
    text(s, "camp_big", 0.85, 2.10, 3.5, 0.75, [[("144", 40, TT, True), (" new runs", 20, NV, True)]], anchor="b")
    text(s, "camp_dem", 0.85, 2.98, 3.5, 0.30, [[("2 new demands", 14, NV, True)]])
    pill(s, "!!Demand1080", 0.85, 3.32, 1.55, 0.40, "1,080 veh/h", NV, pt=14)
    pill(s, "!!Demand1320", 2.50, 3.32, 1.55, 0.40, "1,320 veh/h", NV, pt=14)
    text(s, "camp_eq", 0.85, 3.86, 3.55, 1.80,
         [[("× 8 restriction–plan cells", 14, NV)], [("= 16 contexts", 14, NV, True)],
          [("× 3 policies: SP, DTT, TECO10", 14, NV)], [("× 3 new paired seeds", 14, NV)],
          [("= 144 runs, all completed", 14, TT, True)]], spc=100)
    text(s, "camp_frz", 0.85, 5.78, 3.5, 0.90, [[("Selectors frozen before any new run: nothing refitted.", 13.5, GR,
                                                  True)]], spc=95)
    X0, K = 7.05, 1.45 / 0.05
    text(s, "h_bar", X0, 2.10, 2.2, 0.32, [[("mean regret", 13, GR, True)]])
    text(s, "h_dot", 9.30, 1.92, 3.43, 0.56, [[("each dot: one new context", 12, GR, True)],
                                              [("filled = lowest cost  ·  red = miss, size ∝ regret", 12, GR)]],
         spc=90)
    R = [("fixed", "Fixed DTT", "lowest cost 8/16", DTc, "regret_fixed", 0.049767),
         ("R2", "Rule R2", "lowest cost 14/16", R2c, "regret_R2", 0.012983),
         ("tree", "Tree (R4)", "lowest cost 13/16", TR, "regret_R4_full", 0.009951)]
    rows = {}
    for i, (key, lab, wins, col, rk, mean) in enumerate(R):
        y = 2.62 + i * 0.86
        it = [text(s, f"rl_{key}", 4.75, y - 0.04, 2.25, 0.66, [[(lab, 15, NV, True)], [(wins, 12.5, GR)]],
                   anchor="ctr", spc=90)]
        it.append(shape(s, f"rb_{key}", X0, y + 0.10, mean * K, 0.40, fill=col))
        it.append(text(s, f"rv_{key}", X0 + mean * K + 0.08, y + 0.06, 1.0, 0.48, [[(f"{mean:.3f}", 18, NV, True)]],
                       anchor="ctr"))
        for j in range(16):
            r = CT[f"E{j + 1:03d}"]
            reg = float(r[rk])
            cx, cy = 9.55 + j * 0.198, y + 0.30
            if reg < 1e-9:
                d = 0.13
                it.append(shape(s, f"d_{key}_{j}", cx - d / 2, cy - d / 2, d, d, prst="ellipse", fill=col))
            else:
                d = 0.13 + reg * 0.95
                it.append(shape(s, f"d_{key}_{j}", cx - d / 2, cy - d / 2, d, d, prst="ellipse", fill="F7C9CB",
                                line=RD, lw=15875))
        rows[key] = it
    why = text(s, "why", 4.75, 5.22, 7.98, 1.56,
               [[("Why fewer wins can still mean less regret", 16, "5FC4D3", True)],
                [("R2 misses twice, but one miss costs 0.183 (arterial priority, central restriction, 1,320 veh/h). "
                  "The tree misses three times; its worst costs 0.080.", 15, "FFFFFF")]],
               anchor="ctr", fill=NV, prst="roundRect", ins=0.22, adj=8000, spc=95)
    source(s, "Source: additional campaign E5 (extended version of the paper, §5.3, §6.8, Table 7); context_table.csv. "
              "All 144 runs completed, no collision or teleport.")
    fade = lambda xs, d=0: [(x, "wipe_l" if x.name.startswith("rb_") else "fade", d, 450) for x in xs]
    set_timing(s, [{"stages": [fade(rows["fixed"]), fade(rows["R2"])]}, {"stages": [fade(rows["tree"])]},
                   {"stages": [[(why, "ascend", 0, 500)]]}])


def exception(s):
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="ADDITIONAL VALIDATION · ONE CONTEXT", title="Where the rule goes wrong: 1,320 veh/h",
           kicker="Arterial priority, central corridor restricted. R2's fitted threshold says SP up to 1,440 veh/h.")
    tracker(s, 3)
    y = 2.90
    rl = rail(s, "re", y, 1440, "Arterial priority", "R2's choice by demand")
    thr, thr_t = threshold(s, "re", y - 0.12, y + 0.64, 1440, "fitted threshold 1,440", pt=14, w=2.6)
    geom(thr_t, left=qx(1440) + 0.10, top=y - 0.45)
    thr_t.text_frame.paragraphs[0].alignment = 1
    for q in (720, 1080, 1200, 1320, 1680):
        new = q in (1080, 1320)
        text(s, f"eq{q}", qx(q) - 0.55, y + 0.58, 1.1, 0.30, [[(f"{q:,}", 14 if new else 13, NV if new else GR, new)]],
             align="ctr")
        line(s, f"et{q}", qx(q), y + 0.52, qx(q), y + 0.60, NV, lw=12700)
    mk = pill(s, "!!Demand1320", 10.35, 1.88, 2.35, 0.42, "1,320 veh/h · central", NV, pt=14)
    ptr = shape(s, "ptr", qx(1320) - 0.11, y - 0.17, 0.22, 0.15, prst="triangle", fill=NV, flipV=True)
    r2 = text(s, "r2pick", 5.35, 2.30, 2.25, 0.42, [[("R2 picks SP", 15, NV, True)]], align="ctr", anchor="ctr",
              fill=SPc, prst="roundRect", adj=50000)
    br = [line(s, "br_l", qx(1080), y + 0.94, qx(1320), y + 0.94, RD, lw=28575),
          line(s, "br_a", qx(1080), y + 0.86, qx(1080), y + 1.02, RD, lw=28575),
          line(s, "br_b", qx(1320), y + 0.86, qx(1320), y + 1.02, RD, lw=28575),
          text(s, "br_t", (qx(1080) + qx(1320)) / 2 - 2.6, y + 1.04, 5.2, 0.32,
               [[("observed SP–DTT switch: between 1,080 and 1,320", 14, RD, True)]], align="ctr")]

    def group(tag, x0, q, ctx, best, note):
        r = CT[ctx]
        J = {"SP": float(r["J_SP"]), "TECO10": float(r["J_TECO10"]), "DTT": float(r["J_DTT"])}
        out = [text(s, f"{tag}_h", x0, 4.62, 5.9, 0.34, [[(f"measured at {q} veh/h", 15, NV, True),
                                                         (f"   {note}", 13, GR)]], anchor="ctr")]
        for k, p in enumerate(("SP", "TECO10", "DTT")):
            yy = 5.05 + k * 0.52
            out.append(pill(s, f"{tag}_p{p}", x0, yy, 1.10, 0.40, p, POL[p], pt=13))
            out.append(shape(s, f"{tag}_b{p}", x0 + 1.22, yy + 0.04, J[p] * 3.2, 0.32, fill=POL[p]))
            lab = f"{J[p]:.3f}" + ("  lowest" if p == best else "")
            out.append(text(s, f"{tag}_v{p}", x0 + 1.22 + J[p] * 3.2 + 0.06, yy - 0.02, 1.6, 0.44,
                            [[(lab, 14, TT if p == best else NV, p == best)]], anchor="ctr"))
        return out
    g1320 = group("g13", 6.85, "1,320", "E014", "DTT", "R2 picks SP: regret 0.183")
    g1080 = group("g10", 0.60, "1,080", "E006", "SP", "SP ahead of TECO10")
    sep = line(s, "panel_rule", 6.62, 4.66, 6.62, 6.70, "C3CBD8", lw=9525)
    source(s, "Source: additional campaign E5, contexts E006 and E014 (extended version: §6.3, Table 4, Fig. 5); "
              "costs from context_table.csv, mean of 3 new paired seeds.")
    dx, dy = qx(1320) - 1.175 - 10.35, 2.30 - 1.88
    set_timing(s, [{"stages": [[(mk, ("path", [(0, 0), (dx * 0.5, -0.12), (dx, dy)]), 0, 1100)],
                               [(ptr, "fade", 0, 250)]]},
                   {"stages": [[(r2, "ascend", 0, 450)]]},
                   {"stages": [[(x, "wipe_l" if "_b" in x.name else "fade", 0, 450) for x in g1320]]},
                   {"stages": [[(x, "fade", 0, 400) for x in br + [sep]] + [(x, "wipe_l" if "_b" in x.name else "fade",
                                                                             200, 450) for x in g1080]]}])
    set_morph(s, 900)
