"""Generates every slide of 71 (JS 배열 2) and slides/deck.json.
lib.py has the shared drawing helpers, parts/*.py hold the slides in order (one shared namespace).
Usage (chapter folder): python3 tools/gen.py slides
"""
import glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
g = {"__file__": os.path.join(HERE, "lib.py"), "__name__": "gen"}
for f in [os.path.join(HERE, "lib.py")] + sorted(glob.glob(os.path.join(HERE, "parts", "*.py"))):
    exec(compile(open(f, encoding="utf-8").read(), f, "exec"), g)
