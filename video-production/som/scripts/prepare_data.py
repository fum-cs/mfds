"""Generate all animation data from the updated MFDS course notebooks.

Outputs JSON files into ../remotion/data/ and validation PNGs into
../validation/. Numbers are produced by the exact course code, and every
instrumented run is checked against the plain course function with
np.allclose before anything is written.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common_som import (
    som_course, som_instrumented,
    som_gaussian_course, som_gaussian_instrumented,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "remotion" / "data"
VAL = ROOT / "validation"
DATA.mkdir(parents=True, exist_ok=True)
VAL.mkdir(parents=True, exist_ok=True)


def rl(a, n=5):
    return np.round(np.asarray(a, float), n).tolist()


def save_steps(steps, n=5, extra=None):
    out = []
    for s in steps:
        d = {
            "t": s["t"], "epoch": s["epoch"],
            "x": rl(s["x"], n), "j": s["j"],
            "eps": round(s["eps"], 5), "r": round(s["r"], 5),
            "M_before": rl(s["M_before"], n),
            "M_after": rl(s["M_after"], n),
        }
        if "neighbours" in s:
            d["neighbours"] = s["neighbours"]
        if "alpha" in s:
            d["alpha"] = round(s["alpha"], 5)
            d["sigma"] = round(s["sigma"], 5)
            d["h"] = [round(float(v), 5) for v in s["h"]]
        out.append(d)
    return out


def snaps_json(snaps):
    out = []
    for s in snaps:
        d = {"t": s["t"], "epoch": s["epoch"], "M": rl(s["M"])}
        if "alpha" in s:
            d["alpha"] = round(s["alpha"], 5)
            d["sigma"] = round(s["sigma"], 5)
            d["eps"] = round(s["eps"], 5)
            d["r"] = round(s["r"], 5)
        else:
            d["eps"] = round(s["eps"], 5)
            d["r"] = round(s["r"], 5)
        out.append(d)
    return out


# ---------------------------------------------------------------- V-shaped data
# Notebook cell f93d7256: upright V, horizontal initial chain.
rng = np.random.default_rng(2)
u = rng.uniform(0.0, 1.0, 150)
side = rng.integers(0, 2, 150) * 2 - 1
Xv = np.c_[side * u, u] + rng.normal(0.0, 0.05, (150, 2))

# Current English notebook: 11 fixed 1-D map nodes, horizontal prototypes at x2 = 0.5.
n_nodes = 11
node_v = np.c_[np.arange(n_nodes), np.zeros(n_nodes)]
M0_v = np.c_[np.linspace(0.0, 1.0, n_nodes) - 0.5, np.full(n_nodes, 0.5)]

# Main example: seed=0 (requested main result). Optional comparison: seed=10.
Mv_ref = som_course(Xv, M0_v, epochs=40, R0=2.0, seed=0, node=node_v)
v_windows = set(range(0, 8)) | set(range(2995, 3003)) | set(range(5994, 6000))
Mv, snaps_v, steps_v, total_v = som_instrumented(
    Xv, M0_v, epochs=40, R0=2.0, seed=0, node=node_v,
    snapshot_every=50, snapshot_epochs={0, 19, 39},
    capture_t=v_windows,
)
assert np.allclose(Mv, Mv_ref), "V training mismatch"
assert total_v == 40 * 150

# Optional second run: same data and algorithm, different random visit order.
Mv_alt_ref = som_course(Xv, M0_v, epochs=40, R0=2.0, seed=10, node=node_v)
Mv_alt, _, _, _ = som_instrumented(
    Xv, M0_v, epochs=40, R0=2.0, seed=10, node=node_v,
    snapshot_epochs={39},
)
assert np.allclose(Mv_alt, Mv_alt_ref), "V alternative run mismatch"

(DATA / "vdata.json").write_text(json.dumps({
    "X": rl(Xv), "M0": rl(M0_v), "node": rl(node_v),
    "n_nodes": n_nodes, "epochs": 40, "R0": 2.0, "seed": 0, "total": total_v,
    "snapshots": snaps_json(snaps_v),
    "steps": save_steps(steps_v),
    "final": rl(Mv),
    "alt_final": rl(Mv_alt),
}))
print(f"V data: {len(snaps_v)} snapshots, {len(steps_v)} steps, total={total_v}")

# ---------------------------------------------------------------- 2-D Gaussian mesh
# Notebook cell som-mesh-code.
q = 5
rng = np.random.default_rng(7)
X_mesh = rng.uniform(0.0, 1.0, size=(220, 2))
node_mesh = np.array([[i, j] for i in range(q) for j in range(q)], dtype=float)
axis = np.linspace(0.4, 0.6, q)
M0_mesh = np.array([[x, y] for y in axis for x in axis], dtype=float)

Mmesh_ref = som_gaussian_course(
    X_mesh, M0_mesh, node_mesh, epochs=35,
    alpha0=0.35, alpha1=0.04, sigma0=2.5, sigma1=0.35, seed=0,
)
mesh_windows = set(range(0, 6)) | set(range(3800, 3806)) | set(range(7694, 7700))
Mmesh, snaps_m, steps_m, total_m = som_gaussian_instrumented(
    X_mesh, M0_mesh, node_mesh, epochs=35,
    alpha0=0.35, alpha1=0.04, sigma0=2.5, sigma1=0.35, seed=0,
    snapshot_every=55, snapshot_epochs={0, 17, 34},
    capture_t=mesh_windows,
)
assert np.allclose(Mmesh, Mmesh_ref), "Mesh training mismatch"
assert total_m == 35 * 220

(DATA / "meshdata.json").write_text(json.dumps({
    "q": q, "X": rl(X_mesh), "M0": rl(M0_mesh), "node": rl(node_mesh),
    "epochs": 35, "alpha0": 0.35, "alpha1": 0.04,
    "sigma0": 2.5, "sigma1": 0.35, "seed": 0, "total": total_m,
    "snapshots": snaps_json(snaps_m),
    "steps": save_steps(steps_m),
    "final": rl(Mmesh),
}))
print(f"Mesh data: {len(snaps_m)} snapshots, {len(steps_m)} steps, total={total_m}")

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
    snapshot_every=100, snapshot_epochs={0, 14, 29},
    capture_t=c_windows,
)
assert np.allclose(C, C_ref), "Colour training mismatch"
assert total_c == 30 * 500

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
    "epochs": 30, "R0": 6.0, "seed": 0, "total": total_c,
    "snapshots": snaps_json(snaps_c),
    "steps": save_steps(steps_c),
    "final": rl(C),
    "sample_cells": cell_report,
}))
print(f"Colour data: {len(snaps_c)} snapshots, {len(steps_c)} steps, total={total_c}")

# Remove stale intro data from the old four-video pipeline if present.
stale = DATA / "intro.json"
if stale.exists():
    stale.unlink()

# ---------------------------------------------------------------- Validation images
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
np.save(VAL / "Mmesh_final.npy", Mmesh)

fig, axes = plt.subplots(1, 3, figsize=(13, 4), dpi=100)
fig.patch.set_facecolor("#F6F2EA")
mid_v = snaps_v[[i for i, s in enumerate(snaps_v) if s["epoch"] == 20][0]]["M"]
for ax, M, title in zip(axes, [M0_v, mid_v, Mv], ["initial horizontal chain (x2 = 0.5)", "after epoch 20", "after training"]):
    ax.scatter(Xv[:, 0], Xv[:, 1], s=14, c="#2F5F6B", alpha=0.45)
    ax.plot(M[:, 0], M[:, 1], "-o", c="#C0492F", ms=4, lw=1.8)
    ax.set_title(title); ax.set_xlim(-1.15, 1.15); ax.set_ylim(-0.15, 1.15)
    ax.set_aspect("equal"); ax.grid(alpha=0.2)
fig.tight_layout(); fig.savefig(VAL / "v_final_python.png", dpi=100, facecolor="#F6F2EA")
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(10, 4), dpi=100)
fig.patch.set_facecolor("#F6F2EA")
for ax, M, title in zip(axes, [Mv, Mv_alt], ["main run (seed 0)", "alternate run (seed 10)"]):
    ax.scatter(Xv[:, 0], Xv[:, 1], s=14, c="#2F5F6B", alpha=0.45)
    ax.plot(M[:, 0], M[:, 1], "-o", c="#C0492F", ms=4, lw=1.8)
    ax.set_title(title); ax.set_xlim(-1.15, 1.15); ax.set_ylim(-0.15, 1.15)
    ax.set_aspect("equal"); ax.grid(alpha=0.2)
fig.tight_layout(); fig.savefig(VAL / "v_seed_compare_python.png", dpi=100, facecolor="#F6F2EA")
plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(13, 4), dpi=100)
fig.patch.set_facecolor("#F6F2EA")
mid_m = snaps_m[[i for i, s in enumerate(snaps_m) if s["epoch"] == 18][0]]["M"]
for ax, M, title in zip(axes, [M0_mesh, mid_m, Mmesh], ["initial mesh", "after epoch 18", "after training"]):
    ax.scatter(X_mesh[:, 0], X_mesh[:, 1], s=9, c="#2F5F6B", alpha=0.4)
    for i in range(q):
        for j in range(q):
            k = i * q + j
            if i + 1 < q:
                ax.plot([M[k, 0], M[k + q, 0]], [M[k, 1], M[k + q, 1]], color="#C0492F", lw=1.5)
            if j + 1 < q:
                ax.plot([M[k, 0], M[k + 1, 0]], [M[k, 1], M[k + 1, 1]], color="#C0492F", lw=1.5)
    ax.scatter(M[:, 0], M[:, 1], s=20, color="#C0492F", zorder=3)
    ax.set_title(title); ax.set_xlim(-0.1, 1.1); ax.set_ylim(-0.1, 1.1)
    ax.set_aspect("equal"); ax.grid(alpha=0.15)
fig.tight_layout(); fig.savefig(VAL / "mesh_final_python.png", dpi=100, facecolor="#F6F2EA")
plt.close(fig)

(VAL / "color_sample_cells.json").write_text(json.dumps(cell_report, indent=2))
print("wrote validation images and sample RGB values")
for row in cell_report:
    print(row["cell"], row["rgb"])
