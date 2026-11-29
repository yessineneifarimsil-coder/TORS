import sys, importlib.util
spec = importlib.util.spec_from_file_location('r', '/home/user/TORS/presentation_TORS26_redesign/source/scripts/render.py')
_a = sys.argv; sys.argv = ['x']; r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r); sys.argv = _a
to_pdf, to_png, sheet = r.to_pdf, r.to_png, r.sheet
