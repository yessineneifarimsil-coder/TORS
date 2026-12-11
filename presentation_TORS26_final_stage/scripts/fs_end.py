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
    """At 1,680 veh/h held out, the comparator decides the verdict. One common scale; the fold means are secondary."""
    wipe(s, keep=("!!Chip", "!!Title", "!!Kicker"))
    header(s, chip="PROTOCOL 2 · RESULTS", title="At 1,680 veh/h, the benchmark changes the verdict",
           kicker="The tree beats the training-selected policy. Fixed DTT achieves zero regret.")
    tracker(s, 3)
    X0, K = 6.10, 5.30 / 0.60                      # common scale for both groups: 0 to 0.6 cost units
    band = shape(s, "!!HeldOut1680", 0.50, 1.92, 12.33, 2.30, prst="roundRect", fill=RDL, adj=6000)
    h1 = text(s, "g1_h", 0.75, 1.98, 7.0, 0.36, [[("1,680 veh/h held out", 17, RD, True),
                                                  ("   mean regret, cost units", 13, GR)]], anchor="ctr")
    ROWS_ = [("hind", DTc, "Fixed DTT", "best single policy on the full benchmark", 0.0, "0"),
             ("tree", TR, "Tree", "fitted on the two training levels", 0.14856, "0.149"),
             ("train", MU2, "Fixed TECO10", "selected on those same training levels", 0.58020, "0.580")]
    g1 = [h1]
    for k, (nm, col, lab, sub, v, vt) in enumerate(ROWS_):
        y = 2.42 + k * 0.58
        g1.append(text(s, f"g1_l_{nm}", 0.75, y - 0.04, 5.25, 0.56, [[(lab, 16, NV, True), ("  " + sub, 13.5, GR)]],
                       anchor="ctr", align="r"))
        g1.append(shape(s, f"g1_b_{nm}", X0, y + 0.04, max(v * K, 0.04), 0.40, fill=col))
        g1.append(text(s, f"g1_v_{nm}", X0 + max(v * K, 0.04) + 0.10, y - 0.02, 1.0, 0.52, [[(vt, 20, NV, True)]],
                       anchor="ctr"))
    h2 = text(s, "g2_h", 0.75, 4.36, 7.5, 0.32, [[("Mean of the three folds", 14, NV, True),
                                                  ("   720, 1,200 and 1,680 veh/h held out in turn", 12.5, GR)]],
              anchor="ctr")
    g2 = [h2]
    MEANS = [("hind", DTc, "fixed DTT", 0.03018, "0.030"), ("tree", TR, "tree", 0.07649, "0.076"),
             ("train", MU2, "training-selected policy", 0.22359, "0.224")]
    for k, (nm, col, lab, v, vt) in enumerate(MEANS):
        y = 4.76 + k * 0.33
        g2.append(text(s, f"g2_l_{nm}", 0.75, y - 0.02, 5.25, 0.30, [[(lab, 13, GR)]], anchor="ctr", align="r"))
        g2.append(shape(s, f"g2_b_{nm}", X0, y + 0.03, v * K, 0.22, fill=col))
        g2.append(text(s, f"g2_v_{nm}", X0 + v * K + 0.10, y - 0.03, 1.0, 0.32, [[(vt, 14, NV, True)]],
                       anchor="ctr"))
    ax = line(s, "ax0", X0, 2.36, X0, 5.80, NV, lw=12700)
    tk = ticks(s, "hx", X0, K, [0, 0.2, 0.4, 0.6], 5.80, ["0", "0.2", "0.4", "0.6"])
    note = text(s, "note", 0.60, 6.22, 12.13, 0.56,
                [[("At 720 veh/h the tree slightly beats fixed DTT. At 1,200 they tie.  ", 15, NV, True),
                  ("Fixed DTT is named on the full benchmark, held-out level included.", 13.5, GR)]], anchor="ctr")
    source(s, "Source: paper §6.7, paragraph “Demand-level transfer” (0.58020 and 0.22359 reported); also reproduced "
              "from the archived per-level results.")
    auto = [(ax, "fade", 0, 300)] + [(x, "fade", 0, 300) for x in tk]
    c1 = [(x, "wipe_l" if "_b_" in x.name else "fade", 120 * (i // 3), 500) for i, x in enumerate(g1)]
    c2 = [(x, "wipe_l" if "_b_" in x.name else "fade", 0, 450) for x in g2] + [(note, "fade", 500, 400)]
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
