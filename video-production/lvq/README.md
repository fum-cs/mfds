# LVQ Educational Video Series — Version 1

Silent, subtitle-driven instructional videos for the Learning Vector Quantization lesson of the MFDS course (Ferdowsi University of Mashhad, Department of Computer Science, instructor: Mahmood Amintoosi).

## Source of truth

- English notebook: `notebooks/high-dimensional-spaces/Learning-Vector-Quantization.ipynb`
- Persian notebook: `fa/high-dimensional-spaces/Learning-Vector-Quantization.ipynb`
- Related: `notebooks/high-dimensional-spaces/Vector-Quantization.ipynb`, `notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb`, `notebooks/high-dimensional-spaces/Appendix-Nearest-Centroid-and-Voronoi.md`
- Repository: https://github.com/fum-cs/mfds
- Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Learning-Vector-Quantization.html

The current English notebook is the authority for mathematical notation, parameters, data generation and code. The notebooks are never modified by this workspace.

All datasets, training runs, equations and displayed results come from the course functions. `prepare_data.py` checks every instrumented run against the plain course function with `np.allclose` before writing any data.

## The two videos

| # | File | Composition | Duration | Content |
|---|------|-------------|----------|---------|
| 1 | `exports/01-lvq-fundamentals.mp4` | `LvqFundamentals` | 200 s | LVQ fundamentals: prototypes, nearest-prototype, NCM, Voronoi, LVQ1 rules, training, comparison |
| 2 | `exports/02-lvq-python-implementation.mp4` | `LvqPython` | 180 s | Python implementation walkthrough |

Standard format: 1920×1080, 30 fps, H.264 (CRF 20), video stream only — no audio track.

## Current parameters

- **Mixture data**: 3 classes, 2 features, 100 points per class (train), 50 per class (test); 10 means per class; standardized with training statistics.
- **NCM**: one prototype per class (class mean).
- **K-means**: R=5 prototypes per class, seed=0.
- **LVQ1**: 150 epochs, eps0=0.1, seed=0; ε_epoch = 0.1/(1+epoch).
- NCM train=0.160/test=0.093; K-means train=0.240/test=0.273; LVQ1 train=0.170/test=0.147; median gap to enemy 0.800→1.493.

## Workspace layout

```
lvq/
├── scripts/                    # common_lvq.py, prepare_data.py, build_subs.py, build_equations.py, content_data.py, render.sh, video_data/, narration/, content/
├── remotion/                   # hand-authored Remotion (React + SVG) compositions
├── videos/<slug>/              # metadata.md, narration-en.md, narration-fa.md, subtitles.fa.srt
└── README.md
```

## Rebuild

From `lvq-videos/lvq-v1`:

```bash
bash scripts/render.sh            # data + equations + subtitles/narration + both videos
bash scripts/render.sh video1     # Video 01 only
```

## Conceptual connections

VQ, SOM, and LVQ share prototype-based representation but differ in objective and learning mechanism:
- VQ: unsupervised codebook for compression; no labels.
- SOM: unsupervised, prototypes on a fixed grid with neighbourhood cooperation.
- Nearest-centroid/Voronoi: nearest-prototype classification and decision regions.
- LVQ: supervised, labelled prototypes adapted by attract/repel updates; no grid or neighbourhood.
