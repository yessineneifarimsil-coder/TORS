"""Build TORS26_Conference_Final_Stage.pptx from work/stage.pptx (the v2 deck after scripts/stage_struct.py).
    python3 scripts/stage_struct.py && python3 scripts/build_stage.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from fs_common import *    # noqa: F401,F403
import fs_open, fs_mid, fs_end, fs_close
import fs_notes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "work", "stage.pptx")
OUT = os.environ.get("FS_OUT") or os.path.join(ROOT, "build", "TORS26_Conference_Ready_to_Present.pptx")

prs = Presentation(SRC)
SL = list(prs.slides)
assert len(SL) == 30
S = lambda n: SL[n - 1]

fs_open.cover(S(1))
fs_open.outline(S(2))
fs_open.operator(S(3))
fs_open.flip(S(4), S(3), "A")
fs_open.flip(S(5), S(3), "B")
fs_open.decision(S(6))
fs_open.benchmark(S(7))
fs_open.score(S(8))
fs_mid.matrix(S(9))
fs_mid.intervals(S(10))
fs_mid.congestion(S(11))
fs_mid.divider(S(12), "02", "What do we gain by switching?",
               "Decision value: the regret of each choice, on contexts the selector has not seen.", 2)
fs_mid.loco(S(13))
fs_mid.regret(S(14))
fs_mid.zoom(S(15))
fs_mid.per_vehicle(S(16))
fs_mid.rule(S(17))
fs_mid.divider(S(18), "03", "Does the rule hold at new demand levels?",
               "Validation: first a whole demand level held out, then 144 new runs at two new demands.", 3)
fs_end.heldout_protocol(S(19))
fs_end.heldout_results(S(20))
fs_end.new_runs(S(21))
fs_end.exception(S(22))
fs_close.takeaways(S(23), S(3))
fs_close.thanks(S(24))
fs_close.backups(SL)

# transitions: Morph where one entity is followed from slide to slide, a sober fade elsewhere
MORPH = {3: 1100, 4: 1000, 5: 1200, 6: 900, 7: 900, 10: 900, 13: 1000, 15: 900, 16: 1000, 19: 1000, 20: 1000,
         22: 900, 24: 900}
for n in range(1, 25):
    if n in MORPH:
        set_morph(S(n), MORPH[n])
    else:
        set_fade(S(n))

prs.core_properties.title = ("Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation "
                             "Limits in a Signalised Network")
prs.core_properties.author = "Mohamed Yassine Neifar, Ahmed Frikha, Nadir Farhi"
prs.core_properties.last_modified_by = "Mohamed Yassine Neifar"
fs_notes.apply(SL)
prs.save(OUT)


def fix_content_types(path):
    import shutil, zipfile
    tmp = path + ".tmp"
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "[Content_Types].xml":
                ct = data.decode()
                ct = re.sub(r'<Override PartName="/ppt/media/[^"]+\.jpg" ContentType="image/jpe?g"/>', "", ct)
                if 'Extension="jpg"' not in ct:
                    ct = ct.replace("<Default ", '<Default Extension="jpg" ContentType="image/jpeg"/><Default ', 1)
                data = ct.encode()
            if item.filename == "docProps/app.xml":     # stale slide-title list: the cover now has the official title
                data = data.decode().replace("<vt:lpstr>Context-Dependent Selection of Urban Routing Policies</vt:lpstr>",
                                             "<vt:lpstr>Regime-Dependent Selection of Urban Routing Policies: Decision "
                                             "Value and Generalisation Limits in a Signalised Network</vt:lpstr>").encode()
            zout.writestr(item, data)
    shutil.move(tmp, path)


fix_content_types(OUT)
print("saved", OUT)
