"""Render all LaTeX equations to SVG (vector paths) for the Remotion scenes."""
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

EQS: dict[str, str] = {
    # ---- Video 1: BMU
    "bmu_1": r"j^* = \phantom{\arg\min_i \; \lVert x - w_i \rVert}",
    "bmu_2": r"j^* = \arg\min_i \; \lVert x - w_i \rVert",
    "bmu_3": r"j^* = \arg\min_i \; \lVert x - w_i \rVert",
    # ---- Video 1: standard SOM update, progressive build-up
    "update_1": (
        r"w_i(t+1) = w_i(t)"
        r"\phantom{{} + \alpha(t)\,h_{ci}(t)\,[\,x(t) - w_i(t)\,]}"
    ),
    "update_2": (
        r"w_i(t+1) = w_i(t) + \textcolor{coral}{\alpha(t)}"
        r"\phantom{\,h_{ci}(t)\,[\,x(t) - w_i(t)\,]}"
    ),
    "update_3": (
        r"w_i(t+1) = w_i(t) + \textcolor{coral}{\alpha(t)}\,\textcolor{teal}{h_{ci}(t)}"
        r"\phantom{\,[\,x(t) - w_i(t)\,]}"
    ),
    "update_4": (
        r"w_i(t+1) = w_i(t) + \textcolor{coral}{\alpha(t)}\,\textcolor{teal}{h_{ci}(t)}"
        r"\,[\,x(t) - w_i(t)\,]"
    ),
    "update_5": (
        r"w_i(t+1) = w_i(t) + \textcolor{coral}{\alpha(t)}\,\textcolor{teal}{h_{ci}(t)}"
        r"\,[\,\textcolor{ink}{x(t)} - w_i(t)\,]"
    ),
    # ---- Video 1: schedules
    "schedules": (
        r"\begin{aligned}"
        r"\textcolor{coral}{\alpha(t)} &: \; 1 \;\longrightarrow\; 0 \\[2pt]"
        r"\textcolor{teal}{r(t)} &: \; R_0 \;\longrightarrow\; 0"
        r"\end{aligned}"
    ),
    # ---- Video 2: online update on the V example
    "v_step_1": (
        r"\begin{aligned}"
        r"j^* &= \arg\min_k \; \lVert x - w_k \rVert \\"
        r"&\phantom{w_k \leftarrow w_k + \varepsilon\,(x - w_k), \quad \lVert k - j^* \rVert_{\mathrm{map}} \le r}"
        r"\end{aligned}"
    ),
    "v_step_2": (
        r"\begin{aligned}"
        r"j^* &= \arg\min_k \; \lVert x - w_k \rVert \\"
        r"w_k &\leftarrow w_k + \varepsilon\,(x - w_k), \quad \lVert k - j^* \rVert_{\mathrm{map}} \le r"
        r"\end{aligned}"
    ),
    # ---- Video 3: RGB vectors
    "rgb": r"x = (R, G, B) \in [0,1]^3, \qquad m_i \in [0,1]^3",
    # ---- Video 4: code <-> maths
    "code_bmu": r"j = \arg\min_i \lVert M_i - x \rVert^2",
    "code_update": r"M_i \;\leftarrow\; M_i + \alpha\,(x - M_i), \qquad i \in N_{j}(r)",
    "code_sched": (
        r"\alpha(t) = 1 - \frac{t}{\text{total}}, \qquad "
        r"r(t) = R_0\left(1 - \frac{t}{\text{total}-1}\right)"
    ),
}


def build_one(name: str, tex_body: str) -> None:
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        (td_p / "eq.tex").write_text(PREAMBLE + tex_body + "\n\\end{document}\n", encoding="utf-8")
        env = {"PATH": TEX_BIN + ":/usr/bin:/bin", "HOME": td}
        subprocess.run(
            [TEX_BIN + "/latex", "-interaction=nonstopmode", "eq.tex"],
            cwd=td, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        svg = td_p / "eq.svg"
        subprocess.run(
            [TEX_BIN + "/dvisvgm", "--no-fonts", "--exact", "eq.dvi", "-o", str(svg)],
            cwd=td, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        target = OUT / f"{name}.svg"
        shutil.copyfile(svg, target)
        hdr = target.read_text(encoding="utf-8").split("<defs>")[0]
        m = re.search(r"viewBox='([^']+)'", hdr)
        print(name, m.group(1) if m else "?")


def main() -> None:
    for name, body in EQS.items():
        build_one(name, "$\\displaystyle " + body + "$")
    print(f"rendered {len(EQS)} equation SVGs into {OUT}")


if __name__ == "__main__":
    main()
