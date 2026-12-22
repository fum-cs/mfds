"""Generate all animation data for the LVQ video series.

Outputs JSON files into ../remotion/data/ and validation images into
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

from common_lvq import (
    lvq1_course, lvq1_instrumented, predict,
    kmeans_prototypes, nearest_class_mean_prototypes,
    make_mixture, standardize, random_prototypes,
    median_gap_to_enemy,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "remotion" / "data"
VAL = ROOT / "validation"
DATA.mkdir(parents=True, exist_ok=True)
VAL.mkdir(parents=True, exist_ok=True)


def rl(a, n=5):
    return np.round(np.asarray(a, float), n).tolist()


def save_steps(steps, n=5):
    out = []
    for s in steps:
        d = {
            "t": s["t"], "epoch": s["epoch"],
            "x": rl(s["x"], n), "j": s["j"],
            "eps": round(s["eps"], 5),
            "label": s["label"], "proto_class": s["proto_class"],
            "M_before": rl(s["M_before"], n),
            "M_after": rl(s["M_after"], n),
        }
        out.append(d)
    return out


def snaps_json(snaps):
    out = []
    for s in snaps:
        d = {"t": s["t"], "epoch": s["epoch"], "eps": round(s["eps"], 5), "M": rl(s["M"])}
        out.append(d)
    return out


# ---------------------------------------------------------------- 3-class mixture data
X_train, y_train = make_mixture(n_per_class=100, n_means=10, seed=0)
X_test, y_test = make_mixture(n_per_class=50, n_means=10, seed=1)
X_train, X_test = standardize(X_train, X_test)

COLORS = np.array(["#2B6CB0", "#C0492F", "#B87A0A"])

# NCM prototypes
means, mean_class = nearest_class_mean_prototypes(X_train, y_train)

# K-means prototypes (R=5)
protos_km, class_km = kmeans_prototypes(X_train, y_train, R=5, seed=0)

# LVQ1 training
protos_lvq, class_lvq, errors, snaps_lvq, steps_lvq, total_lvq = lvq1_instrumented(
    X_train, y_train, protos_km, class_km,
    epochs=150, eps0=0.1, seed=0,
    snapshot_every=500, snapshot_epochs={0, 149},
    capture_t=set(range(0, 5)) | set(range(14995, 15000)),
)
# Verify against course function
m_ref, c_ref, _ = lvq1_course(X_train, y_train, protos_km, class_km, epochs=150, eps0=0.1, seed=0)
assert np.allclose(protos_lvq, m_ref), "LVQ training mismatch"
assert np.array_equal(class_lvq, c_ref), "LVQ class mismatch"

# Training/test errors
ncm_train_err = (predict(X_train, means, mean_class) != y_train).mean()
ncm_test_err = (predict(X_test, means, mean_class) != y_test).mean()
km_train_err = (predict(X_train, protos_km, class_km) != y_train).mean()
km_test_err = (predict(X_test, protos_km, class_km) != y_test).mean()
lvq_train_err = (predict(X_train, protos_lvq, class_lvq) != y_train).mean()
lvq_test_err = (predict(X_test, protos_lvq, class_lvq) != y_test).mean()

print(f"NCM:  train={ncm_train_err:.3f}  test={ncm_test_err:.3f}")
print(f"KM:   train={km_train_err:.3f}  test={km_test_err:.3f}")
print(f"LVQ:  train={lvq_train_err:.3f}  test={lvq_test_err:.3f}")
print(f"median gap before LVQ: {median_gap_to_enemy(protos_km, class_km):.3f}")
print(f"median gap after  LVQ: {median_gap_to_enemy(protos_lvq, class_lvq):.3f}")

# Save main data
(DATA / "lvqdata.json").write_text(json.dumps({
    "X_train": rl(X_train), "y_train": y_train.tolist(),
    "X_test": rl(X_test), "y_test": y_test.tolist(),
    "ncm_protos": rl(means), "ncm_class": mean_class.tolist(),
    "km_protos": rl(protos_km), "km_class": class_km.tolist(),
    "lvq_protos": rl(protos_lvq), "lvq_class": class_lvq.tolist(),
    "epochs": 150, "eps0": 0.1, "seed": 0, "total": total_lvq,
    "errors": [round(float(e), 5) for e in errors],
    "snapshots": snaps_json(snaps_lvq),
    "steps": save_steps(steps_lvq),
    "ncm_train_err": round(float(ncm_train_err), 4),
    "ncm_test_err": round(float(ncm_test_err), 4),
    "km_train_err": round(float(km_train_err), 4),
    "km_test_err": round(float(km_test_err), 4),
    "lvq_train_err": round(float(lvq_train_err), 4),
    "lvq_test_err": round(float(lvq_test_err), 4),
    "gap_before": round(float(median_gap_to_enemy(protos_km, class_km)), 4),
    "gap_after": round(float(median_gap_to_enemy(protos_lvq, class_lvq)), 4),
}))

# Save a step example for the single-update visualization
single_step = steps_lvq[:1][0] if steps_lvq else None
if single_step:
    (DATA / "single_step.json").write_text(json.dumps({
        "t": single_step["t"], "epoch": single_step["epoch"],
        "x": rl(single_step["x"]), "j": single_step["j"],
        "eps": round(single_step["eps"], 5),
        "label": single_step["label"], "proto_class": single_step["proto_class"],
        "M_before": rl(single_step["M_before"]),
        "M_after": rl(single_step["M_after"]),
    }))

# Validation images
fig, axes = plt.subplots(1, 3, figsize=(16, 4.8), dpi=100)
fig.patch.set_facecolor("#F6F2EA")
pad = 0.4
xs = np.linspace(X_train[:, 0].min() - pad, X_train[:, 0].max() + pad, 300)
ys = np.linspace(X_train[:, 1].min() - pad, X_train[:, 1].max() + pad, 300)
xx, yy = np.meshgrid(xs, ys)

def plot_regions(ax, protos, pclass, title):
    zz = predict(np.c_[xx.ravel(), yy.ravel()], protos, pclass).reshape(xx.shape)
    ax.contourf(xx, yy, zz, levels=[-0.5, 0.5, 1.5, 2.5], colors=["#2B6CB0", "#C0492F", "#B87A0A"], alpha=0.15)
    for k in range(3):
        ax.scatter(X_train[y_train == k, 0], X_train[y_train == k, 1], s=10, color=COLORS[k], alpha=0.5)
    ax.scatter(protos[:, 0], protos[:, 1], c=COLORS[pclass], marker="*", s=200, edgecolor="black", linewidth=0.7)
    ax.set_title(title, fontsize=11)

plot_regions(axes[0], means, mean_class, "NCM (1 per class)")
plot_regions(axes[1], protos_km, class_km, "K-means (5 per class)")
plot_regions(axes[2], protos_lvq, class_lvq, "LVQ1 (5 per class)")
fig.tight_layout()
fig.savefig(VAL / "lvq_regions_python.png", dpi=100, facecolor="#F6F2EA")
plt.close(fig)

# Training error curve
fig, ax = plt.subplots(figsize=(7, 4), dpi=100)
fig.patch.set_facecolor("#F6F2EA")
ax.plot(errors, color="#2B6CB0")
ax.set_xlabel("epoch"); ax.set_ylabel("training error")
ax.set_title("LVQ1 training error"); ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(VAL / "lvq_errors_python.png", dpi=100, facecolor="#F6F2EA")
plt.close(fig)

print(f"wrote lvqdata.json ({len(snaps_lvq)} snapshots, {len(steps_lvq)} steps)")
print("wrote validation images")
