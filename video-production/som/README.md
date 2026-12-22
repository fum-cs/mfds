# SOM Educational Video Series — Version 4 (revised five-video series)

Silent, subtitle-driven instructional videos for the Self-Organizing Maps lesson of the MFDS course (Ferdowsi University of Mashhad, Department of Computer Science, instructor: Mahmood Amintoosi).

## Source of truth

- English notebook: `notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb`
- Persian notebook: `fa/high-dimensional-spaces/Self-Organizing-Maps.ipynb`
- Repository: https://github.com/fum-cs/mfds
- Course page: https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.html

The current English notebook is the authority for mathematical notation, parameters, data generation and code. The Persian notebook is used for Persian terminology and explanatory depth. The notebooks are never modified by this workspace.

All datasets, training runs, equations and displayed results come from the course functions. `prepare_data.py` checks every instrumented run against the plain course function with `np.allclose` before writing any data.

## The five videos

| # | File | Composition | Duration | Content |
|---|------|-------------|----------|---------|
| 1 | `exports/01-som-fundamentals-v-example.mp4` | `SomFundamentalsV` | 289 s | SOM introduction, model, BMU, update, schedules, V example (11-node 1-D chain), optional second run |
| 2 | `exports/02-som-python-v-example.mp4` | `SomPythonV` | 215 s | Python implementation of the V-shaped example |
| 3 | `exports/03-som-2d-gaussian-mesh.mp4` | `SomMesh` | 217 s | 5×5 mesh, Gaussian neighbourhood, α/σ schedules |
| 4 | `exports/04-som-python-2d-example.mp4` | `SomPythonMesh` | 191 s | Python implementation of the Gaussian mesh |
| 5 | `exports/05-som-colour-organization.mp4` | `SomColour` | 199 s | RGB colour organization plus concise Python walkthrough |

Standard format: 1920×1080, 30 fps, H.264 (CRF 20), video stream only — no audio track.

### Video 01 resolution comparison

- `exports/01-som-fundamentals-1080p.mp4` — 1920×1080, 30 fps, H.264, no audio (copy of the standard export).
- `exports/01-som-fundamentals-720p.mp4` — 1280×720, 30 fps, H.264, no audio (rendered from the same Remotion composition with `--scale=0.6666666667`, not a post-encode resize).

## Current parameters

- **V-shaped example**: 150 observations from seed 2, upright V, vertex at bottom, Gaussian noise 0.05; `n_nodes = 11`; `node_v` is the fixed 1-D map; `M0_v = np.c_[np.linspace(0, 1, 11) - 0.5, np.full(11, 0.5)]` (horizontal at height 0.5); `som(..., epochs=40, R0=2.0, seed=0, node=node_v)`; hard-radius update; 6000 updates. An optional comparison shows the same data with `seed=10` (different random visit order), which folds near the vertex.
- **2-D mesh**: 220 uniform points in the unit square from seed 7; 5×5 grid; `axis = np.linspace(0.4, 0.6, 5)`; `M0_mesh` built from that axis; `som_gaussian(..., epochs=35, alpha0=0.35, alpha1=0.04, sigma0=2.5, sigma1=0.35, seed=0)`; Gaussian neighbourhood; 7700 updates.
- **Colour example**: 500 RGB samples and 144 initial prototypes from seed 4; 12×12 map; hard-radius `som(..., epochs=30, R0=6.0, seed=0, node=node_c)`; 15000 updates; display `C.reshape(12, 12, 3)` with nearest-neighbour interpolation, origin lower.
- Optional spherical/manifold example is intentionally excluded.

## Workspace layout

```
som-v2/
├── exports/                     # rendered MP4s + Video 01 1080p/720p comparison
├── deliverables/<slug>/         # narration-en.md, narration-fa.md, subtitles.fa.srt, metadata.md, thumbnail.png
├── subtitles/                   # Persian SRT files
├── validation/                  # Python ground truth, subtitle layout report, sample RGB cells
├── assets/                      # university logo, Yas font (source copies)
├── public/                      # runtime assets: logo, equation SVGs, subtitle PNG strips
├── scripts/
│   ├── common_som.py            # course `som`, `som_gaussian` + instrumented copies
│   ├── prepare_data.py          # training data, snapshots, steps, validation outputs (with np.allclose asserts)
│   ├── build_equations.py       # LaTeX (pdflatex + dvisvgm) -> vector SVG equations
│   ├── video_data/v1..v5.py     # per-video slide text, Persian cues, narration scripts, metadata
│   ├── content_data.py          # combines V1..V5 as VIDEOS
│   ├── build_subs.py            # Yas subtitle strips, SRT, timing JSON, readable slides, narration, metadata
│   ├── build_thumbnails.py      # representative frame -> thumbnail.png
│   ├── render.sh                # one-command rebuild of the series + Video 01 comparison + thumbnails
│   ├── narration/               # complete bilingual narration scripts by scene + README
│   └── content/                 # generated readable per-video English slides + Persian cues with times
├── remotion/                    # hand-authored Remotion (React + SVG) compositions
│   ├── Root.tsx, VideoFrame.tsx, lib.tsx, theme.ts, widgets.tsx
│   ├── scenes/                  # FundamentalVScenes, PythonVScenes, MeshScenes, PythonMeshScenes, ColourScenes
│   └── data/                    # generated JSON (training runs + timings)
└── README.md
```

## Layout standard

- Branding (top-left, exact order): Ferdowsi University of Mashhad / Department of Computer Science / Mahmood Amintoosi.
- English slide title 44 px, subtitle 24 px; scene labels 21–30 px; code 20–24 px; equations 44–150 px.
- Slide/section number lower-left (`NN / total`) above the subtitle tray.
- Persian subtitles: Yas font 44 px, strip 1840×130 px, tray top 902 px; single-line cues checked by `build_subs.py`, max width 1760 px.
- Silent output: no narration, music, sound effects, or audio stream.

## Rebuild

From `som-videos/som-v2`:

```bash
bash scripts/render.sh            # data + equations + subtitles/narration + all five videos + Video 01 comparison + thumbnails
bash scripts/render.sh video1     # Video 01 only (including 1080p and 720p comparison files)
```

## Revision notes (version 4)

- V example updated to the current notebook: 11 nodes, initial horizontal chain at y = 0.5, data noise 0.05; main result uses seed 0; optional seed 10 run shows a visible fold near the vertex.
- Video 02 slide 3 and its narration now distinguish `Xv` and `M0_v` (both in one 2-D feature space) from `node_v` (fixed 1-D map topology). The schedules equation is below the code panel.
- Mesh initialization updated to `np.linspace(0.4, 0.6, q)` in Videos 03 and 04; Gaussian neighbourhood preserved.
- Standalone wording: unnecessary seed, notebook, lesson and course references removed from narration, subtitles, slides and descriptions. Persian subtitles use Persian names for Greek letters and keep code/math variables in Latin notation.
- Complete English and Persian narration scripts added under `scripts/narration/`, aligned with final scene timings.
