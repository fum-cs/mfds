import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
        ax.text(0.05, y, ln, fontsize=15, transform=ax.transAxes, wrap=True)
        y -= 0.12
    save(fig, name)

# motivation
text_fig("Limitations of linear models",
  [r"Linear model: $f(x)=w^T x + b$",
   "Nonlinear data (circles, XOR) cannot be separated by a hyperplane.",
   "Need a nonlinear representation."], "motivation.png")

# featuremap
text_fig("Feature map",
  [r"$\phi: \mathcal{X} \to \mathcal{F}$",
   r"Example: $\phi(x) = [x,\; x^2]^T$",
   "Nonlinear relation in X becomes linear in F."], "featuremap.png")

# kerneltrick
text_fig("The Kernel Trick",
  [r"$K(x,z)=\langle \phi(x),\phi(z)\rangle$",
   "Algorithms need inner products, not explicit vectors.",
   "Replace $x_i^T x_j$ with $K(x_i,x_j)$."], "kerneltrick.png")

# kernels
text_fig("Common kernels",
  [r"Linear: $K(x,z)=x^T z$",
   r"Polynomial: $K(x,z)=(\gamma x^T z+c)^d$",
   r"RBF: $K(x,z)=\exp(-\gamma\|x-z\|^2)$",
   r"$\gamma = 1/(2\sigma^2)$"], "kernels.png")

# gram
text_fig("Gram matrix",
  [r"$K_{ij}=K(x_i,x_j)$",
   "Symmetric for symmetric kernels.",
   r"PSD: $a^T K a \geq 0$ for all $a$."], "gram.png")

# mercer
text_fig("Mercer's theorem",
  ["Continuous symmetric K on compact X.",
   "Valid iff Gram matrices are PSD for all finite sets.",
   "Finite criterion is necessary; classical theorem adds continuity."], "mercer.png")

# operations
text_fig("Operations in feature space",
  [r"$\|\phi(x)-\phi(z)\|^2 = K(x,x)+K(z,z)-2K(x,z)$",
   r"$\|\phi(x)\|^2 = K(x,x)$",
   "Mean and centering computable via K."], "operations.png")

# kernelization
text_fig("Kernelization",
  ["Kernelize when computations use inner products.",
   "Examples: Kernel PCA, Kernel Ridge Regression, Kernel K-means.",
   "Replace dot products with kernel evaluations."], "kernelization.png")

# summary
text_fig("Summary",
  ["Kernel mimics high-dimensional feature representation.",
   "No explicit construction of phi.",
   "Validity via PSD and Mercer."], "summary.png")

print("ALL DIAGRAMS DONE")
