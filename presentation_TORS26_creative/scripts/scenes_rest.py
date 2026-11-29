"""Scenes 09, 13, 14, 17, 20, 21, 23, 24, 25 (edits in place on the v2 deck)."""
from lib import *  # noqa: F401,F403


def s09(s):
    """08 -> 09: the D009 cell (Morph) decomposes into configurations and three paired seeds."""
    names = lambda pre: [x for x in s.shapes if any(x.name.startswith(p) for p in pre)]
    port = ["SP", "DTT", "TECO10"]
    other = ["TECO05", "TECO15", "ECO"]
    g = []
    for grp in (port, other):
        st = []
        head = sh(s, "g_Deci") if grp is port else None
        if head is not None:
            st.append((head, "fade", 0, 300))
        else:
            st += [(sh(s, "g_Allo"), "fade", 0, 300), (sh(s, "g_Diag"), "fade", 0, 300)]
        for k, nm in enumerate(grp):
            st.append((sh(s, f"cx_{nm}"), "wipe_l", k * 90, 350))
            for pre in ("cfg_", "cfgsym_", "cfglab_"):
                if has(s, pre + nm):
                    st.append((sh(s, pre + nm), "fade", 150 + k * 90, 300))
            st.append((sh(s, f"sx_{nm}"), "wipe_l", 350 + k * 90, 250))
            for j in range(3):
                st.append((sh(s, f"seed_{nm}_{j}"), "zoom", 450 + k * 90 + j * 70, 250))
        if grp is port:
            st.append((sh(s, "seed_head"), "fade", 450, 300))
        g.append({"stages": [st]})
    g.append({"stages": [[(sh(s, "pair_card"), "fade", 0, 400), (sh(s, "pair_text"), "fade", 0, 400),
                          (sh(s, "cases"), "fade", 300, 400)]]})
    set_timing(s, g)


def s13(s):
    set_paras(sh(s, "footer_source"), ["Mean of 3 paired seeds per context. Intervals combine the sampled levels with "
                                       "1,080 and 1,320 veh/h (hollow rings, new seeds); 7 of 8 resolved at both ends."])
    for nm in ("int_l0", "int_l1", "int_l2", "int_t0", "int_t1", "int_t2", "int_x2"):
        set_size(sh(s, nm), 15)


def s14(s):
    X = lambda q: 4.84 + (q - 720) * 0.007
    # exception label under its own frame; observed-change label to the right of it
    ex = sh(s, "exc_lab")
    geom(ex, left=X(1080) - 0.45, top=5.86, width=X(1320) - X(1080) + 0.90, height=0.55)
    ex.text_frame.paragraphs[0].alignment = 2
    set_paras(ex, ["central restriction"])
    r = ex.text_frame.paragraphs[0].runs[0]
    r.font.size = Emu(15 * 12700)
    p2 = ex.text_frame.add_paragraph()
    p2.alignment = 2
    rr = p2.add_run()
    rr.text = "1,080–1,320"
    rr.font.size, rr.font.bold, rr.font.name = Emu(15 * 12700), True, "Calibri"
    rr.font.color.rgb = RGBColor.from_string(CORAL)
    ob = sh(s, "obslab1")
    geom(ob, left=X(1320) + 0.40, top=5.83, width=12.80 - X(1320) - 0.40)
    set_size(ob, 15)
    set_size(sh(s, "obslab0"), 15)
    cav = sh(s, "caveat")
    remove(cav)
    # click 2: coral exception frame + the 1,320 marker against the 1,440 threshold
    frame = shape(s, "exc_frame", X(1080) - 0.30, 5.08, X(1320) - X(1080) + 0.52, 1.40, "roundRect", fill=None,
                  line=CORAL, lw=25400, dash="dash", adj=9000)
    mark = line(s, "mk1320", X(1320), 4.45, X(1320), 5.08, CORAL, 25400, dash="sysDash")
    arr = line(s, "mk_arrow", X(1320) + 0.04, 4.60, 9.86, 4.60, CORAL, 22225, head="triangle", tail="triangle")
    lab = text(s, "mk_lab", X(1320) + 0.03, 4.68, 9.86 - X(1320) - 0.06, 0.30, [[("R2: SP", 12, CORAL, True)]],
               align="ctr", anchor="ctr")
    cav2 = text(s, "caveat", 0.60, 6.50, 12.13, 0.45,
                [[("With a central restriction, DTT already leads at 1,320 veh/h. ", 19, CORAL, True),
                  ("R2 still chooses SP.", 19, NAVY, True)]])
    append_groups(s, [{"stages": [[(frame, "fade", 0, 400), (mark, "wipe_b", 200, 300), (arr, "wipe_l", 400, 400),
                                   (lab, "fade", 400, 400), (cav2, "fade", 700, 400)]]}])


def s17(s):
    """Bracket that follows the remaining gap: R2/R4 down to the hindsight floor."""
    g = sh(s, "guide")
    y2, y0 = 5.28, 6.00
    dl = line(s, "rem_guide", 4.90, y2, 6.80, y2, LGREY, 12700, dash="dash")
    br = line(s, "rem_bar", 6.85, y2, 6.85, y0, GREY, 19050)
    t1 = line(s, "rem_t1", 6.78, y2, 6.92, y2, GREY, 19050)
    lab = text(s, "rem_lab", 6.95, y2 - 0.02, 0.75, 0.70, [[("0.00606", 13, GREY, True)], [("left", 13, GREY)]])
    for x in (dl, br, t1, lab):
        clone_anim(s, g, x)


def s20(s):
    set_paras(sh(s, "hl0"), ["Fixed DTT · hindsight", "identified on the full benchmark: a retrospective reference"])
    set_paras(sh(s, "hl2"), ["Fixed TECO10 · training-chosen", "fixed policy selected on the training contexts"])


def s21(s):
    set_paras(sh(s, "hl0"), ["Fixed DTT · hindsight", "named from the full benchmark"])
    set_paras(sh(s, "hl2"), ["Fixed policy · training-chosen", "best on each fold’s training levels"])
    set_paras(sh(s, "deftxt0"), ["Fixed DTT · hindsight", "named with the whole benchmark in view: a retrospective reference"])
    set_paras(sh(s, "deftxt1"), ["Fixed policy · training-chosen", "chosen from the training levels only: DTT, DTT, TECO10"])


def s23(s):
    set_paras(sh(s, "ev_head"), ["Three sampled demands, plus two validation demands"])
    set_paras(sh(s, "ev_sub"), ["8 contexts × 3 paired seeds per level; 1,080 and 1,320 veh/h added on the same network "
                                "(144 runs, new seeds)"])


def s24(s):
    set_paras(sh(s, "find1"), ["What switching is worth", "two thresholds close 79.9% of the gap (−13.00\xa0s, −30.71\xa0g "
                               "CO₂ per vehicle); frozen R2 outperformed fixed DTT at both intermediate demands."])
    set_paras(sh(s, "find2"), ["Where it stops", "unseen 1,680 veh/h: tree 0.149, training-chosen TECO10 0.580, "
                               "hindsight DTT 0. Same network only."])
    set_morph(s, 400) if False else None


def s25(s):
    d = sh(s, "!!D")
    geom(d, left=11.95, top=3.85, width=0.80, height=0.80)
    set_size(d, 22)


def apply(SL, prs, REG, SPT, SEEDS, BYQ):
    s09(SL[8])
    s13(SL[12])
    s14(SL[13])
    s17(SL[16])
    s20(SL[19])
    s21(SL[20])
    s23(SL[22])
    s24(SL[23])
    s25(SL[24])
    set_morph(SL[8], 1000)      # 08 -> 09
    set_morph(SL[12], 1000)     # 12 -> 13
    set_morph(SL[15], 1000)     # 15 -> 16
    set_morph(SL[24], 700)      # 24 -> 25, brief
