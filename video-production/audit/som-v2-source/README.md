# SOM Educational Video Series — Version 2

New silent, subtitle-driven video series for the Self-Organizing Maps (SOM) lesson of the MFDS course (Ferdowsi University of Mashhad, Department of Computer Science, instructor: Mahmood Amintoosi).

## Source of truth

The updated, merged course notebooks on `main` of `https://github.com/fum-cs/mfds`:

- English: `notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb`
- Persian: `fa/high-dimensional-spaces/Self-Organizing-Maps.ipynb`

All numbers, datasets, training runs, equations and teaching claims follow these two lessons. The previous videos were **not** used as content sources; they were only inspected for branding and layout problems and are archived here untouched.

## Workspace layout

```
som-videos/
├── archive/                     # previous projects, moved here unchanged
│   ├── som-video/
│   ├── som-explainer/
│   ├── som-code-explainer/
│   └── som-color-code-explainer/
└── som-v2/                      # new, self-contained production workspace
    ├── exports/                 # four final silent MP4 videos
    ├── subtitles/               # Persian SRT files
    ├── validation/              # Python-generated ground-truth outputs (colour grids, V result, RGB table)
    ├── assets/                  # university logo, Yas font (source copies)
    ├── public/                  # runtime assets for Remotion: logo, equation SVGs, subtitle PNG strips
    ├── scripts/
    │   ├── common_som.py        # course `som()` code + instrumented copy (same numbers)
    │   ├── prepare_data.py      # training data, snapshots, step windows, validation outputs
    │   ├── build_equations.py   # LaTeX (pdflatex + dvisvgm) -> vector SVG equations
    │   ├── content_data.py      # English slide text + Persian subtitle script + timing
    │   ├── build_subs.py        # Yas subtitle strips (Pillow/RTL), SRT, timing JSON, scripts
    │   ├── render.sh            # one-command rebuild of the series
    │   └── content/             # readable per-video scripts (English slides + Persian cues with times)
    ├── remotion/                # hand-authored Remotion (React + SVG) compositions
    │   ├── Root.tsx             # four compositions: SomIntro, SomVData, SomColor, SomPython
    │   ├── VideoFrame.tsx       # global chrome: branding, titles, subtitle tray
    │   ├── lib.tsx, theme.ts    # shared UI, plots, equations, helpers
    │   ├── scenes/              # IntroScenes, VScenes, ColorScenes, PythonScenes
    │   └── data/                # generated JSON (course SOM training runs + timings)
    └── README.md
```

## The four videos

| # | File | Composition | Duration |
|---|------|-------------|----------|
| 1 | `exports/01-som-introduction.mp4` | `SomIntro` | 188 s |
| 2 | `exports/02-som-v-shaped-data.mp4` | `SomVData` | 165 s |
| 3 | `exports/03-som-color-organization.mp4` | `SomColor` | 170 s |
| 4 | `exports/04-som-python-implementation.mp4` | `SomPython` | 232 s |

Format: 1920×1080, 30 fps, H.264 (CRF 20), **video stream only — no audio track**.

## Design rules used

- **No audio at all**: no narration, music or effects; Remotion output is remuxed with `-an`.
- **Two information channels**: English slide text/visuals + Persian explanatory subtitles (not literal translations). Each cue is ≤ 2 lines.
- **Branding**: reused from `som-explainer` (logo + university name + department + instructor below the department) in the top-left corner, small enough not to consume content space.
- **Layout**: titles at y = 124 (well above content), content between y = 205 and 772, subtitle tray enlarged to 290 px with a 196 px strip (the old `som-code-explainer` strip was 128 px; +53%).
- **Persian typography**: Yas font, rendered to PNG strips with Pillow + Raqm (RTL shaping, mixed Latin terms). Subscript/incompatible glyphs were removed from subtitle text.
- **Equations**: typeset with LaTeX (`amsmath`, `xcolor`) and converted to vector SVG paths by `dvisvgm`; progressive build-up shown by staged `\phantom` variants.
- **Animation**: data-driven from actual course training runs, not decorative.

## Data and colour validation

`prepare_data.py` re-runs the exact course `som()` loop and asserts equality with an instrumented copy (`np.allclose`) before writing JSON:

- V example: `rng = default_rng(2)`, 150 points, 20-node 1-D chain, `epochs=40, R0=2.0, seed=0`, total 6000 updates. Snapshots every 50 updates; detailed update steps around t = 0–7, 2995–3002, 5994–5999.
- Colour example: `rng = default_rng(4)`, 500 RGB samples, 12×12 map (144 prototypes), `epochs=30, R0=6.0, seed=0`, total 15000 updates. Snapshots every 100 updates; detailed steps around t = 0–4, 3000–3004, 14995–14999. The video displays `C.reshape(12,12,3)` with origin lower and nearest-neighbour cells; sampled cell RGB values on screen come from `validation/color_sample_cells.json` and match the Python run.
- Intro illustration: 5×5 grid on 220 uniform 2-D points, same online rule (only to visualize the mechanism).
- Ground-truth outputs: `validation/color_final_python.png`, `validation/color_initial_python.png`, `validation/v_final_python.png`, `validation/C_final.npy`, `validation/Mv_final.npy`, `validation/color_sample_cells.json`.

## Regenerate everything

From `som-videos/som-v2`:

```bash
bash scripts/render.sh           # data + equations + subtitles + all four videos
bash scripts/render.sh video1    # a single video
```

Direct rendering requires `remotion-composer/node_modules` (already present in the OpenMontage checkout); `remotion/node_modules` is a symlink to it and `render.sh` runs `npx remotion render` from `remotion-composer/`.

## Known limitations

- The V example uses the course's default `som` settings (`epochs=40, R0=2.0, seed=0`) because the updated notebook no longer includes an explicit V training call. With these defaults the final chain follows both arms but keeps one short bridging segment across the arms; this is actual algorithm output and is labelled in the video as an example that the map may stretch or fold.
- The colour map organization is the actual output of the course run. Some colours are similar because the SOM compresses a 3-D cube onto a 2-D grid; no colours were edited.
- H.264 yuv420p encoding can shift saturated RGB cell colours slightly (a few code values) compared with the Python RGB arrays; the prototype colours fed to the renderer are exact.
