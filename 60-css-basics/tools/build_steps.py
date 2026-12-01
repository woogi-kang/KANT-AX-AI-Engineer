"""Writes tools/steps/<name>/ (a copy of the example pages with a smaller or broken style.css) for the deck's screenshots.
The final pages are examples/profile and examples/cafe-site. Usage (in the chapter folder): python3 tools/build_steps.py"""
import os, shutil, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
STEPS = os.path.join(HERE, "steps")
shutil.rmtree(STEPS, ignore_errors=True)
FINAL = open(os.path.join(ROOT, "examples/profile/style.css")).read()


def rule(sel):
    """The final profile rule for a selector, as written in examples/profile/style.css."""
    m = re.search(r"(^|\n)(" + re.escape(sel) + r" \{.*?\n\}\n)", FINAL, re.S)
    return m.group(2)


def make(name, css, page="profile", href="style.css"):
    d = os.path.join(STEPS, name)
    shutil.copytree(os.path.join(ROOT, "examples", page), d)
    html = open(os.path.join(d, "index.html")).read()
    if css is None:
        html = html.replace('    <link rel="stylesheet" href="style.css" />\n', "")
        os.remove(os.path.join(d, "style.css"))
    else:
        html = html.replace('href="style.css"', f'href="{href}"')
        open(os.path.join(d, "style.css"), "w").write(css)  # href may be misspelled on purpose: the file keeps its right name
    open(os.path.join(d, "index.html"), "w").write(html)


make("none", None)
make("h1tomato", "h1 {\n  color: tomato;\n}\n")
make("ptag", "p {\n  color: teal;\n}\n")
make("hello", ".hello {\n  color: tomato;\n}\n")
make("contact", "#contact {\n  color: tomato;\n}\n")
make("group", "h1,\nh2 {\n  color: #2459c9;\n}\n")
make("nav", "nav a {\n  color: tomato;\n}\n")
# the same page, built up the way the deck builds it: text properties, then colors, then the header band and links
x1 = (rule("body").replace("  color: #1d2330;\n", "") + "\n" + rule("h1").replace("  color: #2459c9;\n", "") + "\n" + rule(".hello").replace("  color: #4a5262;\n", "") + "\n"
      + rule("h2") + "\n" + rule("footer").replace("  color: #6a7180;\n", ""))
x2 = (rule("body") + "\n" + rule("h1") + "\n" + rule(".hello") + "\n" + rule("h2") + "\n" + rule("footer"))
make("x1", x1)
make("x2", x2)
make("x3", FINAL)
# mistakes
make("e-semicolon", "h1 {\n  color: tomato\n  font-size: 60px;\n  font-weight: 400;\n}\n")
make("e-dot", "hello {\n  color: tomato;\n}\n")
make("e-class", ".helo {\n  color: tomato;\n}\n")
make("e-404", "h1 {\n  color: tomato;\n}\n", href="sytle.css")
# the cafe page
make("cafe-none", None, page="cafe-site")
make("cafe-tag", "h3 {\n  color: #6b4423;\n}\n\np {\n  color: #c2410c;\n}\n", page="cafe-site")
print("steps written:", sorted(os.listdir(STEPS)))
