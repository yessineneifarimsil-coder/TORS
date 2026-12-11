"""Structural step for TORS26_Conference_Final_Stage.pptx (before any content edit).
From the v2 deck (../presentation_TORS26_deck_animated/TORS26_Conference_Deck_Animated_Morph_v2.pptx):
  - duplicate the signal-flip slide (file slide3.xml) -> flip A (balanced) and flip B (arterial priority);
  - move the agenda slide (slide5.xml) to position 2, where it becomes the outline;
  - drop the chapter-01 divider (slide8.xml): the outline opens section 1;
  - sections: Opening / Policy choice / Decision value / Validation / Conclusion / Backup.
Writes work/stage.pptx."""
import os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = ("/root/.claude/skills/synced/7948ecce-7287-4ca6-b53c-63819196b296_e8c7c931-f631-4197-9da5-a88b3ef18e10/"
      "pptx/scripts")
U = os.path.join(ROOT, "work", "unz")
shutil.rmtree(U, ignore_errors=True)
os.makedirs(U)
zipfile.ZipFile(os.path.join(os.path.dirname(ROOT), "presentation_TORS26_deck_animated",
                             "TORS26_Conference_Deck_Animated_Morph_v2.pptx")).extractall(U)

out = subprocess.run([sys.executable, os.path.join(SK, "add_slide.py"), U, "slide3.xml", "--after", "slide3.xml"],
                     check=True, capture_output=True, text=True).stdout
new = re.search(r"(slide\d+\.xml)", out).group(1)
print("flip B =", new)

pp = os.path.join(U, "ppt", "presentation.xml")
rp = os.path.join(U, "ppt", "_rels", "presentation.xml.rels")
p, r = open(pp).read(), open(rp).read()
tg = {m.group(1): m.group(2) for m in re.finditer(r'Id="(rId\d+)"[^>]*Target="slides/(slide\d+\.xml)"', r)}
tg.update({m.group(2): m.group(1) for m in re.finditer(r'Target="slides/(slide\d+\.xml)"[^>]*Id="(rId\d+)"', r)})
ids = re.findall(r'<p:sldId id="(\d+)" r:id="(rId\d+)"/>', p)
byfile = {tg[rid]: (i, rid) for i, rid in ids}
order = ["slide1.xml", "slide5.xml", "slide2.xml", "slide3.xml", new, "slide4.xml", "slide6.xml", "slide7.xml",
         "slide9.xml", "slide10.xml", "slide11.xml", "slide12.xml", "slide13.xml", "slide14.xml", "slide15.xml",
         "slide16.xml", "slide17.xml", "slide18.xml", "slide19.xml", "slide20.xml", "slide21.xml", "slide22.xml",
         "slide23.xml", "slide24.xml"] + [f"slide{k}.xml" for k in range(25, 31)]
assert len(order) == 30 and "slide8.xml" not in order
lst = "".join(f'<p:sldId id="{byfile[f][0]}" r:id="{byfile[f][1]}"/>' for f in order)
p = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", "<p:sldIdLst>" + lst + "</p:sldIdLst>", p, flags=re.S)
sid = [byfile[f][0] for f in order]
SECT = [("Opening", 0, 2), ("Policy choice", 2, 11), ("Decision value", 11, 17), ("Validation", 17, 22),
        ("Conclusion", 22, 24), ("Backup", 24, 30)]
old = re.search(r"<p14:sectionLst[^>]*>.*?</p14:sectionLst>", p, re.S).group(0)
guids = re.findall(r'id="(\{[0-9A-F-]+\})"', old)
sec = ('<p14:sectionLst xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main">'
       + "".join(f'<p14:section name="{n}" id="{guids[k]}"><p14:sldIdLst>'
                 + "".join(f'<p14:sldId id="{x}"/>' for x in sid[a:b]) + "</p14:sldIdLst></p14:section>"
                 for k, (n, a, b) in enumerate(SECT)) + "</p14:sectionLst>")
p = p.replace(old, sec)
open(pp, "w").write(p)
subprocess.run([sys.executable, os.path.join(SK, "clean.py"), U], check=True, capture_output=True)
dst = os.path.join(ROOT, "work", "stage.pptx")
if os.path.exists(dst):
    os.remove(dst)
subprocess.run(["zip", "-qXrD", dst, "."], cwd=U, check=True)
print("saved", dst)
