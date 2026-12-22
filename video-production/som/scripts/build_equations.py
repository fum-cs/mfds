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
    # ---- BMU
    "bmu_1": r"j^* = \phantom{\arg\min_k \; \lVert x - m_k \rVert}",
    "bmu_2": r"j^* = \arg\min_k \; \lVert x - m_k \rVert",
    # ---- general update, progressive build-up
    "update_1": (
        r"m_k(t+1) = m_k(t)"
        r"\phantom{{} + \varepsilon(t)\,h(\lVert j^*-k \rVert_{\mathrm{map}})\,[\,x(t)-m_k(t)\,]}"
    ),
    "update_2": (
        r"m_k(t+1) = m_k(t) + \textcolor{coral}{\varepsilon(t)}"
        r"\phantom{\,h(\lVert j^*-k \rVert_{\mathrm{map}})\,[\,x(t)-m_k(t)\,]}"
    ),
    "update_3": (
        r"m_k(t+1) = m_k(t) + \textcolor{coral}{\varepsilon(t)}\,\textcolor{teal}{h(\lVert j^*-k \rVert_{\mathrm{map}})}"
        r"\phantom{\,[\,x(t)-m_k(t)\,]}"
    ),
    "update_4": (
        r"m_k(t+1) = m_k(t) + \textcolor{coral}{\varepsilon(t)}\,\textcolor{teal}{h(\lVert j^*-k \rVert_{\mathrm{map}})}"
        r"\,[\,\textcolor{ink}{x(t)}-m_k(t)\,]"
    ),
    # ---- hard-radius update
    "hard_update": (
        r"\begin{aligned}"
        r"m_k &\leftarrow m_k + \varepsilon\,(x - m_k) \\[2pt]"
        r"&\text{for all } k \text{ with } \lVert j^* - k \rVert_{\mathrm{map}} \le r"
        r"\end{aligned}"
    ),
    # ---- Gaussian neighbourhood function
    "gaussian_h": r"h_{cj}(t) = \exp\!\left(-\frac{\lVert r_j - r_c \rVert^2}{2\,\sigma(t)^2}\right)",
    # ---- schedules
    "hard_sched": (
        r"\begin{aligned}"
        r"\textcolor{coral}{\varepsilon(t)} &= 1 - \frac{t}{\text{total}} \\[3pt]"
        r"\textcolor{teal}{r(t)} &= R_0\left(1 - \frac{t}{\text{total}-1}\right)"
        r"\end{aligned}"
    ),
    "gauss_sched": (
        r"\begin{aligned}"
        r"\textcolor{coral}{\alpha(t)} &= \alpha_0 + (\alpha_1-\alpha_0)\,\frac{t}{\text{total}-1} \\[3pt]"
        r"\textcolor{teal}{\sigma(t)} &= \sigma_0 + (\sigma_1-\sigma_0)\,\frac{t}{\text{total}-1}"
        r"\end{aligned}"
    ),
    # ---- V data definition
    "v_data": r"x = (\mathrm{side}\cdot u,\; u) + \text{noise}, \quad u\in[0,1],\;\; \mathrm{side}\in\{-1,+1\}",
    # ---- mesh Gaussian update
    "mesh_update": r"m_k \leftarrow m_k + \alpha\,h_{cj}(x - m_k)",
    # ---- RGB vectors
    "rgb": r"x = (R, G, B) \in [0,1]^3, \qquad m_i \in [0,1]^3",
    # ---- code <-> maths
    "code_bmu": r"j = \arg\min_i \lVert M_i - x \rVert^2",
    "code_update_hard": r"M_i \leftarrow M_i + \varepsilon\,(x - M_i), \qquad i \in N_j(r)",
    "code_update_gauss": r"M_i \leftarrow M_i + \alpha\,h_{ji}\,(x - M_i), \qquad h_{ji}=e^{-\lVert r_i-r_j\rVert^2/(2\sigma^2)}",
    "code_sched_hard": (
        r"\varepsilon(t) = 1 - \frac{t}{\text{total}}, \qquad "
        r"r(t) = R_0\left(1 - \frac{t}{\text{total}-1}\right)"
    ),
    "code_sched_gauss": (
        r"\alpha(t) = \alpha_0 + (\alpha_1-\alpha_0)\frac{t}{\text{total}-1}, \quad "
        r"\sigma(t) = \sigma_0 + (\sigma_1-\sigma_0)\frac{t}{\text{total}-1}"
    ),
    "code_h": r"h = \exp\!\left(-\frac{\lVert \mathrm{node} - \mathrm{node}[j] \rVert^2}{2\sigma^2}\right)",
    "code_reshape": r"C.\mathrm{reshape}(Q, Q, 3), \qquad Q = 12",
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
