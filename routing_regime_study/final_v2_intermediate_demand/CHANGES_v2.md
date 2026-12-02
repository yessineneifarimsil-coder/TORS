# v2 — intermediate-demand validation (E5)

Copy of `../final/` (left unchanged) with the 144-run extension integrated. Source of every new number:
`tors26_extension_intermediate_demand/results/` (runs_144.csv, summary.json, sp_dtt_margins_intermediate.json).

| Place | Change |
|---|---|
| Abstract | one sentence on E5 (frozen selectors, regret 0.00995–0.01298 vs 0.04977, TECO10 effect in 2 of 8 contexts) |
| §5.1 Experimental design | E5 added to the list of experiments |
| §5.3 Switching-boundary resolution | the paragraph saying the 144 runs were not executed is replaced by the E5 design: pinned environment, D014 replay reproduced exactly, selectors frozen before the runs, new seeds 8201–8203 |
| §6.3 Resolution of the switching boundary | narrowed brackets + Table 4 (SP–DTT margins at 1080 and 1320 veh/h) |
| new §6.8 Validation at intermediate demand | Table 7 (frozen selectors on 16 new contexts) and Fig. 5 (SP–TECO10 gap under arterial priority) |
| §6.11 Limitations, §7 Conclusion | resolution sentence and last paragraph updated |

Compiles cleanly with pdfLaTeX + BibTeX (no undefined reference, no overfull box): 24 pages.
Not changed: title, author block (anonymous), references.

## Correction (R2 thresholds)

§6.3, end of the paragraph on the E5 brackets: the sentence "Both fitted R2 thresholds, 960 and 1440 veh/h, lie inside
the narrowed intervals" is replaced. The thresholds are now described as fitted parameters of the selection rule, not
estimates of the brackets, with the counter-example the brackets give: arterial priority, central restriction,
1320 veh/h (E014), where DTT has the lowest cost and R2 still selects SP (regret 0.183, `context_table.csv`).
Recompiled: 24 pages, no undefined reference, no overfull box.
