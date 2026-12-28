import os, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import rbf_kernel

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "public", "diagrams")
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".png"):
        os.remove(os.path.join(OUT, f))

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=120)
    plt.close(fig)
    print("wrote", name)

def text_fig(title, lines, name, figsize=(10, 6)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")
    ax.set_title(title, fontsize=18, fontweight="bold")
    y = 0.9
    for ln in lines:
        ax.text(0.05, y, ln, fontsize=15, transform=ax.transAxes)
        y -= 0.12
    save(fig, name)

text_fig("Motivation",
  [r"$y=f(x)+\varepsilon$", "Linear model fails on nonlinear data.",
   r"$f(x)=w^T\phi(x)$ in feature space."], "motivation.png")

text_fig("Feature-space model",
  [r"$\min_w \sum_i (y_i-w^T\phi(x_i))^2$",
   "Primal needs explicit phi."], "featuremodel.png")

text_fig("Dual representation",
  [r"$w=\sum_i \alpha_i \phi(x_i)$",
   r"$\hat y(x)=\sum_i \alpha_i K(x_i,x)$"], "dual.png")

text_fig("Kernel matrix",
  [r"$K_{ij}=K(x_i,x_j)$",
   r"$\hat y = K\alpha$"], "kernelmatrix.png")

text_fig("Unregularized solution",
  [r"$\min_\alpha \|y-K\alpha\|^2$",
   r"$\alpha=K^{-1}y$ (if invertible)",
   "Exact interpolation under invertibility."], "unregularized.png")

text_fig("Kernel Ridge Regression",
  [r"$\min_\alpha \|y-K\alpha\|^2+\lambda\alpha^T K\alpha$",
   r"$\alpha=(K+\lambda I)^{-1}y$"], "krr.png")

text_fig("Prediction",
  [r"$k_*=[K(x_*,x_i)]$",
   r"$\hat y(x_*)=k_*^T\alpha$"], "prediction.png")

# experiment
np.random.seed(42)
X = np.linspace(-3, 3, 50)[:, None]
y = np.sin(X).ravel() + 0.1*np.random.randn(50)
gamma = 0.5
K = rbf_kernel(X, X, gamma=gamma)
for lam in [0.0, 1e-2]:
    alpha = np.linalg.solve(K + (lam if lam>0 else 1e-9)*np.eye(len(X)), y) if lam>0 else np.linalg.solve(K, y)
Xt = np.linspace(-3.5, 3.5, 200)[:, None]
Kt = rbf_kernel(Xt, X, gamma=gamma)
yp = Kt @ alpha
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(X, y, color="blue", alpha=0.6, s=20, label="data")
ax.plot(Xt, np.sin(Xt), "k--", alpha=0.7, label="true")
ax.plot(Xt, yp, "r-", label="KRR")
ax.legend(); ax.set_title("Kernel ridge regression (RBF)")
save(fig, "experiment.png")

text_fig("Computational considerations",
  ["O(n^2) memory, O(n^3) solve.",
   "Dual needed for nonlinear kernels."], "computational.png")

text_fig("Summary",
  ["Regularized regression in implicit space.",
   "Kernels avoid explicit features."], "summary.png")

print("ALL DIAGRAMS DONE")
