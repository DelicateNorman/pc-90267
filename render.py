"""Optional print version, run from this directory."""

from pathlib import Path
from subprocess import run

files = "statement orders stack defects layers counts exceptions induction size checks".split()
src = [Path(f + ".md").read_text() for f in files]
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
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
