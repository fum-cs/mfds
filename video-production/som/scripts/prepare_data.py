"""Generate all animation data from the updated MFDS course notebooks.

Outputs JSON files into ../remotion/data/ and validation PNGs into
../validation/. Numbers are produced by the exact course `som()` code.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common_som import som_course, som_instrumented

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "remotion" / "data"
VAL = ROOT / "validation"
DATA.mkdir(parents=True, exist_ok=True)
VAL.mkdir(parents=True, exist_ok=True)


def rl(a, n=5):
    return np.round(np.asarray(a, float), n).tolist()


def rll(seq, n=5):
    return [[[rl(row, n) for row in mat] for mat in [m]] for m in seq] if False else [rl(s, n) for s in seq]


def save_steps(steps, n=5):
    out = []
    for s in steps:
        out.append({
            "t": s["t"], "epoch": s["epoch"],
            "x": rl(s["x"], n), "j": s["j"],
            "neighbours": s["neighbours"],
            "eps": round(s["eps"], 5), "r": round(s["r"], 5),
            "M_before": rl(s["M_before"], n),
            "M_after": rl(s["M_after"], n),
        })
    return out


# ---------------------------------------------------------------- V-shaped data
rng = np.random.default_rng(2)
u = rng.uniform(0.0, 1.0, 150)
side = rng.integers(0, 2, 150) * 2 - 1
Xv = np.c_[side * u, u] + rng.normal(0.0, 0.06, (150, 2))

n_nodes = 20
node_v = np.c_[np.arange(n_nodes), np.zeros(n_nodes)]
M0_v = np.c_[np.full(n_nodes, 0.55), np.linspace(-0.6, 0.6, n_nodes)]

# plain course call (reference)
Mv_ref = som_course(Xv, M0_v, epochs=40, R0=2.0, seed=0, node=node_v)
# instrumented call with windows: early, middle, late
v_windows = set(range(0, 8)) | set(range(2995, 3003)) | set(range(5994, 6000))
Mv, snaps_v, steps_v, total_v = som_instrumented(
    Xv, M0_v, epochs=40, R0=2.0, seed=0, node=node_v,
    snapshot_every=50, capture_t=v_windows,
)
assert np.allclose(Mv, Mv_ref), "V training mismatch"
assert total_v == 40 * 150

(DATA / "vdata.json").write_text(json.dumps({
    "X": rl(Xv), "M0": rl(M0_v), "node": rl(node_v),
    "epochs": 40, "R0": 2.0, "total": total_v,
    "snapshots": [{"t": s["t"], "epoch": s["epoch"], "eps": round(s["eps"], 5),
                   "r": round(s["r"], 5), "M": rl(s["M"])} for s in snaps_v],
    "steps": save_steps(steps_v),
    "final": rl(Mv),
}))
print(f"V data: {len(snaps_v)} snapshots, {len(steps_v)} steps, total={total_v}")

# ---------------------------------------------------------------- Colour example
Q = 12
node_c = np.array([[i, j] for i in range(Q) for j in range(Q)], float)
rng = np.random.default_rng(4)
colours = rng.uniform(0.0, 1.0, size=(500, 3))
C0 = rng.uniform(0.0, 1.0, size=(Q * Q, 3))

C_ref = som_course(colours, C0, epochs=30, R0=6.0, seed=0, node=node_c)
c_windows = set(range(0, 5)) | set(range(3000, 3005)) | set(range(14995, 15000))
C, snaps_c, steps_c, total_c = som_instrumented(
    colours, C0, epochs=30, R0=6.0, seed=0, node=node_c,
    snapshot_every=100, capture_t=c_windows,
)
assert np.allclose(C, C_ref), "Colour training mismatch"
assert total_c == 30 * 500

# numerical validation sample cells (row-major reshape order, origin lower)
sample_cells = [(0, 0), (3, 5), (6, 6), (9, 3), (11, 11)]
cell_report = []
for (r_, c_) in sample_cells:
    idx = r_ * Q + c_
    cell_report.append({
        "cell": [r_, c_], "index": idx,
        "rgb": [round(float(v), 5) for v in C[idx]],
        "rgb_initial": [round(float(v), 5) for v in C0[idx]],
    })

(DATA / "color.json").write_text(json.dumps({
    "Q": Q, "colours": rl(colours), "C0": rl(C0), "node": rl(node_c),
    "epochs": 30, "R0": 6.0, "total": total_c,
    "snapshots": [{"t": s["t"], "epoch": s["epoch"], "eps": round(s["eps"], 5),
                   "r": round(s["r"], 5), "M": rl(s["M"])} for s in snaps_c],
    "steps": save_steps(steps_c),
    "final": rl(C),
    "sample_cells": cell_report,
}))
print(f"Colour data: {len(snaps_c)} snapshots, {len(steps_c)} steps, total={total_c}")

# ---------------------------------------------------------------- Intro illustration (5x5 grid, 2-D cloud)
q = 5
node_i = np.array([[i, j] for i in range(q) for j in range(q)], float)
rng = np.random.default_rng(7)
Xi = rng.uniform(0.0, 1.0, size=(220, 2))
# regular initial sheet (illustrative 5x5 grid of weight vectors)
xs = np.linspace(0.2, 0.8, q)
M0_i = np.array([[xs[j], xs[i]] for i in range(q) for j in range(q)], float)
i_windows = set(range(0, 6)) | set(range(2500, 2506)) | set(range(6500, 6506))
M_i, snaps_i, steps_i, total_i = som_instrumented(
    Xi, M0_i, epochs=35, R0=2.6, seed=0, node=node_i,
    snapshot_every=70, capture_t=i_windows,
)
(DATA / "intro.json").write_text(json.dumps({
    "q": q, "X": rl(Xi), "M0": rl(M0_i), "node": rl(node_i),
    "epochs": 35, "R0": 2.6, "total": total_i,
    "snapshots": [{"t": s["t"], "epoch": s["epoch"], "eps": round(s["eps"], 5),
                   "r": round(s["r"], 5), "M": rl(s["M"])} for s in snaps_i],
    "steps": save_steps(steps_i),
    "final": rl(M_i),
}))
print(f"Intro data: {len(snaps_i)} snapshots, {len(steps_i)} steps, total={total_i}")

# ---------------------------------------------------------------- Validation images from Python
def save_grid_png(M, path, title):
    fig, ax = plt.subplots(figsize=(6, 6), dpi=100)
    fig.patch.set_facecolor("#F6F2EA")
    ax.imshow(np.asarray(M).reshape(Q, Q, 3), origin="lower", interpolation="nearest")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=100, facecolor="#F6F2EA")
    plt.close(fig)


save_grid_png(C0, VAL / "color_initial_python.png", "C0.reshape(12,12,3) - initial")
save_grid_png(C, VAL / "color_final_python.png", "C.reshape(12,12,3) - final (course code)")
np.save(VAL / "C_final.npy", C)
np.save(VAL / "C0.npy", C0)
np.save(VAL / "Mv_final.npy", Mv)

fig, ax = plt.subplots(figsize=(6, 5), dpi=100)
fig.patch.set_facecolor("#F6F2EA")
ax.scatter(Xv[:, 0], Xv[:, 1], s=14, c="#2F5F6B", alpha=0.7)
ax.plot(Mv[:, 0], Mv[:, 1], "-o", c="#C0492F", ms=5, lw=1.8)
ax.set_aspect("equal"); ax.set_title("V data + final chain (course code)")
fig.tight_layout(); fig.savefig(VAL / "v_final_python.png", dpi=100, facecolor="#F6F2EA")
plt.close(fig)

(VAL / "color_sample_cells.json").write_text(json.dumps(cell_report, indent=2))
print("wrote validation images and sample RGB values")
for row in cell_report:
    print(row["cell"], row["rgb"])
