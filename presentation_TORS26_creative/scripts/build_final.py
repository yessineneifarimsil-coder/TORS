"""Build TORS26_Conference_15min_Morph_Final.pptx from TORS26_Conference_15min_Morph_Avance.pptx (copy).
  1. slide 22: one-line title, subtitle starting "At both validation demands";
  2. slides 13-14: timing rebuilt with one intended entrance per object (repeated copies removed);
  3. slide 11: R0 portfolio SP, DTT, TECO10 and its decision wording; notes for 11 and 22.
Everything else (10 Morph pairs, motion paths, 41 clicks, notes timing) is kept."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from pptx import Presentation
import lib
from lib import *          # noqa: F401,F403
import notes as N
import notes_morph as NM
from build_morph_like import LIKE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(os.path.dirname(ROOT), "tors26_extension_intermediate_demand", "results")
SRC = os.environ.get("TORS_SRC") or os.path.join(ROOT, "TORS26_Conference_15min_Morph_Avance.pptx")
OUT = os.environ.get("TORS_OUT") or os.path.join(ROOT, "build", "TORS26_Conference_15min_Morph_Final.pptx")
FONT = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf", 1000)
S = json.load(open(os.path.join(EXT, "summary.json")))
assert S["all_16"]["fixed"]["n"] == 16

prs = Presentation(SRC)
SL = list(prs.slides)
assert len(SL) == 25

# ------------------------------------------------------------------ 13-14: one entrance per object
for n in (13, 14):
    s = SL[n - 1]
    set_timing(s, read_effects(s, dedupe=True, like=LIKE, tag=f"slide {n}"))

# ------------------------------------------------------------------ 22: title on one line
s = SL[21]
t = sh(s, "title")
t.text_frame.paragraphs[0].runs[0].text = "Frozen R2 beats fixed DTT"
assert len(t.text_frame.paragraphs[0].runs) == 1
assert FONT.getlength("Frozen R2 beats fixed DTT") / 1000 * 44 / 72 < 11.0
set_size(t, 44)
sub = sh(s, "val_sub")
r = sub.text_frame.paragraphs[0].runs
r[0].text = "At both validation demands: "
r[0].font.bold = True
r[0].font.color.rgb = RGBColor.from_string(TEAL)
r[1].text = "16 new contexts · 144 simulations · new paired seeds · same network"
r[1].font.bold = False
r[1].font.color.rgb = RGBColor.from_string(INK)
geom(sub, top=1.58)
set_paras(sh(s, "footer_source"), ["E5: 1,080 and 1,320 veh/h × 4 restrictions × 2 signal plans × SP, DTT, TECO10 × "
                                   "seeds 8201–8203. Selectors frozen on the 24 original contexts before the new runs."])

# ------------------------------------------------------------------ 11: R0 row
s = SL[10]
m = sh(s, "m_R0")
set_paras(m, ["Best fixed training policy", "One policy for the entire test fold"])
for x in [x for x in s.shapes if x.name.startswith(("out_R0_", "outl_R0_"))]:
    remove(x)
SYM = {"SP": ("ellipse", SPC), "DTT": ("triangle", AMBER), "TECO10": ("diamond", TECOC)}
ref = sh(s, "out_R4_SP")
y = 2.45
for j, p in enumerate(("SP", "DTT", "TECO10")):              # same order and positions as R4
    pr, col = SYM[p]
    x0 = 10.10 + j * 0.95
    shape(s, f"out_R0_{p}", x0, y - 0.30, 0.36, 0.36 if pr != "triangle" else 0.32, pr, fill=col)
    text(s, f"outl_R0_{p}", x0 - 0.30, y + 0.08, 0.96, 0.28, [[(p, 13, col if p != "DTT" else AMBER_D, True)]],
         align="ctr")
assert abs(ref.left / E - 10.10) < 0.01

set_paras(sh(s, "m_R5"), ["Hindsight", "lowest observed cost, known afterwards"])

# ------------------------------------------------------------------ notes
SCRIPT, TAIL = dict(NM.SCRIPT), dict(NM.TAIL)
SCRIPT[11] = ("Four rules, read from left to right: inputs, decision, portfolio. R-zero picks the best fixed policy on "
              "each fold's training data and keeps it for the whole test fold. R-two reads the signal plan and one fitted "
              "demand threshold. R-four is a depth-three tree over all three policies. R-five, hindsight, is only an "
              "evaluation floor.")
TAIL[11] = ("IF ASKED: R0's fixed choice depends on the training data of the fold. With 1,680 veh/h held out, R0 selects "
            "TECO10 on the two training levels (regret 0.580 at 1,680). This training-chosen reference is not the fixed "
            "DTT comparator, which was identified retrospectively on the initial benchmark. R1 (one threshold for both "
            "plans) closes 37.8% of the gap and R3 (a depth-1 tree) 53.1%; R2 and R4 both reach 79.9%. R5 sees the "
            "observed costs and is not a selector.")
SCRIPT[22] = SCRIPT[22].replace("The selectors were frozen before these runs.",
                                "Every selector was frozen before these runs.")
TAIL[22] = TAIL[22] + " Selectors were fixed on the 24 original contexts before any new run (seeds 8201-8203)."
N.apply(SL, SCRIPT, TAIL)

prs.save(OUT)
for tag, gi, before, after, objs in lib.DEDUP_LOG:
    print(f"{tag} click {gi}: {before} entrance effects -> {after} for {objs} objects")
print("saved", OUT)
