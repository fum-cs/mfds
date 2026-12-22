# SOM Video Production Report — Five-Video Series

**Date:** 2026-12-22
**Status:** Five silent videos rendered and exported in the local OpenMontage workspace. Source, narration scripts, subtitles, metadata, and thumbnails committed to MFDS. No clips were changed after the user's review note.

## 1. Implemented structure

| # | Slug | Duration | Composition | Neighbourhood |
|---|------|----------|-------------|---------------|
| 1 | `01-som-fundamentals-v-example` | 251 s | `SomFundamentalsV` | hard-radius (V example) |
| 2 | `02-som-python-v-example` | 215 s | `SomPythonV` | hard-radius |
| 3 | `03-som-2d-gaussian-mesh` | 217 s | `SomMesh` | Gaussian |
| 4 | `04-som-python-2d-example` | 191 s | `SomPythonMesh` | Gaussian |
| 5 | `05-som-colour-organization` | 199 s | `SomColour` | hard-radius (colour) |

Interleaved structure: concept/example → result → Python code. The optional spherical/manifold example is excluded.

## 2. Exact paths

Local production workspace: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2`

- Rendered videos: `exports/<slug>.mp4` (1920×1080, 30 fps, H.264 CRF 20, video-only, no audio)
- Source scripts: `scripts/` (`common_som.py`, `prepare_data.py`, `build_equations.py`, `build_subs.py`, `build_thumbnails.py`, `content_data.py`, `video_data/v1..v5.py`, `render.sh`)
- Remotion source: `remotion/` (`Root.tsx`, `VideoFrame.tsx`, `lib.tsx`, `theme.ts`, `widgets.tsx`, `scenes/*.tsx`)
- Per-video deliverables: `deliverables/<slug>/narration-en.md`, `narration-fa.md`, `subtitles.fa.srt`, `metadata.md`, `thumbnail.png`
- Persian SRT copies: `subtitles/<slug>.fa.srt`

Repository (committed):

- `video-production/som/README.md`
- `video-production/som/scripts/...`
- `video-production/som/remotion/...` (source and timing JSON; large training JSON excluded)
- `video-production/som/videos/<slug>/` (narration scripts, SRT, metadata, thumbnail)

## 3. Decisions resolved from the notebooks

- V example: seed 2 data, upright V with vertex at bottom; 20-node chain; **horizontal** initial prototypes `np.c_[np.linspace(0,1,20), np.zeros(20)]`; training **seed=3**, `epochs=40, R0=2.0`; 6000 updates. Left/right arm terminology used (geometry and Persian notebook agree).
- Mesh example: seed 7 data (220 points); 5×5 grid; `som_gaussian` with `epochs=35, alpha0=0.35, alpha1=0.04, sigma0=2.5, sigma1=0.35, seed=0`; 7700 updates; Gaussian neighbourhood everywhere in video 3/4.
- Colour: seed 4, 500 RGB samples; 12×12 map; hard-radius `som` with `epochs=30, R0=6.0, seed=0`; 15000 updates; `C.reshape(12,12,3)`, origin lower, nearest interpolation.
- Schedules verified against code: `eps = 1 - t/total`, `r = R0(1 - t/(total-1))`, Gaussian `progress = t / max(total-1, 1)`.
- All three runs assert `np.allclose` between instrumented and plain course functions before writing JSON.
- Topology is described as encouraged, not guaranteed; stretching/folding is stated explicitly.

## 4. Visual and technical validation

- All five MP4s: `ffprobe` confirms H.264, 1920×1080, 30 fps, and no audio stream.
- Subtitle strips: Yas 44 px, compact 1840×130 px panel (tray top 902), all 178 cues are single-line, max width 1442.6 px; no clipping (`validation/subtitle_layout.json`).
- Branding moved lower, exact order preserved. Slide number added lower-left (`NN / total`).
- Representative frames inspected for all scenes. V validation image confirms upright V, horizontal initial chain and final chain with folded bridge; mesh validation confirms Gaussian expansion; colour validation confirms actual Python output.

## 5. Unresolved issues / notes for the instructor

1. **Video 2, scene `schedules_mask`:** the rendered schedule equation is drawn over the third line of the code panel. Text is still largely readable, but the overlap is a layout defect. The clip was not re-rendered because the instructor asked not to alter clips.
2. **Video 4, scene `gauss_h`:** layout was corrected before final render; the final frame was inspected and is clean.
3. Old four exports still exist in `som-v2/exports/` alongside the five new ones (`01-som-introduction.mp4`, `02-som-v-shaped-data.mp4`, `03-som-color-organization.mp4`, `04-som-python-implementation.mp4`). They were not deleted.
4. Large training JSON (`vdata.json`, `meshdata.json`, `color.json`) and rendered MP4s are intentionally not committed to GitHub; they are reproducible via `scripts/render.sh`.
5. H.264 yuv420p encoding can shift saturated RGB colours slightly; prototype values fed to the renderer are exact.

## 6. Reproduction

```bash
cd /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2
bash scripts/render.sh
../../.venv/bin/python scripts/build_thumbnails.py
```
