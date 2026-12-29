"""Render LaTeX equations to SVG for the Remotion scenes."""
from __future__ import annotations
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "eq"
OUT.mkdir(parents=True, exist_ok=True)
TEX_BIN = "/data/texlive/2026/bin/x86_64-linux"

PREAMBLE = r"""\documentclass[border=3pt]{standalone}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\definecolor{ink}{HTML}{14171A}
\definecolor{coral}{HTML}{C0492F}
\definecolor{teal}{HTML}{2F5F6B}
\definecolor{dim}{HTML}{6B6F73}
\begin{document}
"""

EQS = {
    "linkage_single": r"d_{\mathrm{single}}(G,H) = \min_{\substack{i\in G\\j\in H}} d(i,j)",
    "linkage_complete": r"d_{\mathrm{complete}}(G,H) = \max_{\substack{i\in G\\j\in H}} d(i,j)",
    "linkage_average": r"d_{\mathrm{average}}(G,H) = \frac{1}{|G||H|}\sum_{i\in G}\sum_{j\in H} d(i,j)",
    "mss_score": (
        r"s(i) = \underbrace{\frac{1}{|G|-1}\sum_{\substack{j\in G\\j\ne i}} d(i,j)}_{\text{average dissimilarity to the rest of }G}"
        r" - \underbrace{\frac{1}{|H|}\sum_{j\in H} d(i,j)}_{\text{average dissimilarity to }H}."
    ),
}


def build_one(name, tex_body):
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        (td_p / "eq.tex").write_text(PREAMBLE + tex_body + "\n\\end{document}\n", encoding="utf-8")
        env = {"PATH": TEX_BIN + ":/usr/bin:/bin", "HOME": td}
        subprocess.run([TEX_BIN + "/latex", "-interaction=nonstopmode", "eq.tex"],
                       cwd=td, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        svg = td_p / "eq.svg"
        subprocess.run([TEX_BIN + "/dvisvgm", "--no-fonts", "--exact", "eq.dvi", "-o", str(svg)],
                       cwd=td, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        target = OUT / f"{name}.svg"
        shutil.copyfile(svg, target)
        hdr = target.read_text(encoding="utf-8").split("<defs>")[0]
        m = re.search(r"viewBox='([^']+)'", hdr)
        print(name, m.group(1) if m else "?")


def main():
    for name, body in EQS.items():
        build_one(name, "$\\displaystyle " + body + "$")
    print(f"rendered {len(EQS)} equation SVGs into {OUT}")


if __name__ == "__main__":
    main()