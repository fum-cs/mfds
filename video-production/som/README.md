# SOM video series — production source (five videos)

Version-controlled source and lightweight deliverables for the five-video SOM series. Rendered MP4s stay in the local OpenMontage workspace.

## Videos

| # | Slug | Title | Scripts/subtitles/thumbnail |
|---|------|-------|------------------------------|
| 1 | `01-som-fundamentals-v-example` | SOM Fundamentals and the V-Shaped Example | `videos/01-som-fundamentals-v-example/` |
| 2 | `02-som-python-v-example` | Python Implementation of the V-Shaped SOM | `videos/02-som-python-v-example/` |
| 3 | `03-som-2d-gaussian-mesh` | Two-Dimensional SOM and the Gaussian Neighbourhood | `videos/03-som-2d-gaussian-mesh/` |
| 4 | `04-som-python-2d-example` | Python Implementation of the Two-Dimensional SOM | `videos/04-som-python-2d-example/` |
| 5 | `05-som-colour-organization` | Colour Organization with a Two-Dimensional SOM | `videos/05-som-colour-organization/` |

Each `videos/<slug>/` folder contains `narration-en.md`, `narration-fa.md`, `subtitles.fa.srt`, `metadata.md` (YouTube/Aparat title, description, tags, objectives, chapters, attribution), and `thumbnail.png`, organized by scene id.

## Source layout

- `scripts/common_som.py`: exact course `som` and `som_gaussian` functions plus instrumented copies.
- `scripts/prepare_data.py`: regenerates all training snapshots/steps and validation outputs; asserts equality with `np.allclose`.
- `scripts/build_equations.py`: LaTeX to SVG equations.
- `scripts/video_data/v1..v5.py`: slide text, Persian cues/timing, English and Persian narration, publication metadata.
- `scripts/content_data.py`, `scripts/build_subs.py`, `scripts/build_thumbnails.py`, `scripts/render.sh`: build entry points.
- `remotion/`: Remotion/React/SVG scene source. Large training JSON and `node_modules` are not committed.

## Commands (in the local production workspace)

```bash
cd /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2
bash scripts/render.sh           # all five videos
bash scripts/render.sh video1    # one video
python scripts/build_thumbnails.py
```

## Inputs and decisions

Primary source: `notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb` and `fa/high-dimensional-spaces/Self-Organizing-Maps.ipynb`.

- V example: seed 2 data, seed 3 training, horizontal initial chain, upright V, hard-radius.
- Mesh example: seed 7 data, seed 0 Gaussian training, 5×5 grid, `alpha 0.35→0.04`, `sigma 2.5→0.35`.
- Colour example: seed 4 data, seed 0 hard-radius training, 12×12 map, 500 RGB samples.
- Optional spherical/manifold example is omitted.

## Validation

- `prepare_data.py` asserts `np.allclose` for V, mesh and colour runs against the plain course functions.
- `build_subs.py` writes `validation/subtitle_layout.json` with lines and width per cue; fails if any cue exceeds 2 lines or 1760 px.
- Every rendered video is checked with `ffprobe` (1920×1080, 30 fps, H.264, no audio) and representative frames. Rendered MP4s are not committed.
