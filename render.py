"""Optional print version, run from this directory."""

import sys
from pathlib import Path
from subprocess import run

files = "statement orders stack defects layers counts exceptions induction size checks".split()
output = "proof.pdf"
if "--double" in sys.argv:
    files = "double minority doubling-bound".split()
    output = "doubling.pdf"
if "--sharing" in sys.argv:
    files = "sharing short stack defects many families lone budget".split()
    output = "sharing.pdf"
if "--eventual" in sys.argv:
    files = (
        "eventual strong strong-layers strong-families strong-lone all-sizes method-limit"
    ).split()
    output = "eventual.pdf"
src = [Path(f + ".md").read_text() for f in files]
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        output,
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=24mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(src),
    text=True,
    check=True,
)
