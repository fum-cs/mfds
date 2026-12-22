# SOM v2 Source Audit Snapshot

## 1. Actual location of the production project

- Production project: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2`
- OpenMontage root: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage`
- MFDS repository: `/data/git/fum-cs/mfds`
- Snapshot directory: `/data/git/fum-cs/mfds/video-production/audit/som-v2-source/`
- Audit report: `/data/git/fum-cs/mfds/video-production/audit/SOM_V2_SOURCE_AUDIT.md`
- Inspection date/time: 2026-12-22 07:04:50 +0330 (03:34:50 UTC)

## 2. MFDS Git state at inspection time

- Branch: `main`
- HEAD commit: `eb253f5acd407127f5923284cbd83e20808c1290` (Merge pull request #9)
- Working tree: clean (no uncommitted changes before this task)
- Remote: `origin https://github.com/fum-cs/mfds.git`

## 3. Production project Git state

- The production project is **not** its own Git repository.
- It lives inside the OpenMontage repository at `som-videos/som-v2`.
- OpenMontage HEAD commit: `ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745`
- OpenMontage working tree status before this task: `som-videos/` is untracked; `.local/` and two guide markdown files are also untracked. No modifications to tracked files.
- `remotion/node_modules` is a symlink to `../../../remotion-composer/node_modules` (not copied).

## 4. Directory structure of the collected snapshot

```
video-production/audit/som-v2-source/
  README.md
  SYSTEM_PROMPT.md
  assets/
    fum-logo.png
  public/
    fum-logo.png
    eq/
      bmu_1.svg ... v_step_2.svg   (15 files)
  remotion/
    index.tsx
    Root.tsx
    theme.ts
    lib.tsx
    VideoFrame.tsx
    scenes/
      IntroScenes.tsx
      VScenes.tsx
      ColorScenes.tsx
      PythonScenes.tsx
    data/
      video1.json
      video2.json
      video3.json
      video4.json
  scripts/
    common_som.py
    prepare_data.py
    build_equations.py
    content_data.py
    build_subs.py
    render.sh
    content/
      01-som-introduction.md
      02-som-v-shaped-data.md
      03-som-color-organization.md
      04-som-python-implementation.md
  subtitles/
    01-som-introduction.fa.srt
    02-som-v-shaped-data.fa.srt
    03-som-color-organization.fa.srt
    04-som-python-implementation.fa.srt
  validation/
    color_sample_cells.json
```

Total: 47 files, about 628 KB. Excluded files are listed in section 10.

## 5. Role of each major source file

### Remotion source

- `remotion/index.tsx` — registers the `Root` component with Remotion.
- `remotion/Root.tsx` — defines the four compositions `SomIntro`, `SomVData`, `SomColor`, `SomPython`; maps timing JSON (`video1..4.json`) and data JSON (`intro.json`, `vdata.json`, `color.json`) into `VideoFrame`.
- `remotion/theme.ts` — canvas size (1920×1080), colour palette, font families, subtitle tray/strip geometry constants, title/subtitle/content coordinates, and TypeScript types for scenes/cues/timing.
- `remotion/lib.tsx` — shared helpers and components: math/colour helpers, `PlotPanel`, `Eq` (equation SVG image), `CodeView`, `ColorGrid`, `Canvas`, `SubtitleStrip`, `SubTray`, `Branding`.
- `remotion/VideoFrame.tsx` — global chrome: board grid, scene sequencing, branding, title/subtitle text, subtitle tray, fade in/out.
- `remotion/scenes/IntroScenes.tsx` — scenes for video 1 (SOM mechanism, BMU, update, schedules, neighbourhood).
- `remotion/scenes/VScenes.tsx` — scenes for video 2 (V-shaped data, training, final chain).
- `remotion/scenes/ColorScenes.tsx` — scenes for video 3 (RGB colour organization).
- `remotion/scenes/PythonScenes.tsx` — scenes for video 4 (code walkthrough).

### Python scripts

- `scripts/common_som.py` — `som_course()` (exact course function) and `som_instrumented()` (same algorithm with read-only recording hooks).
- `scripts/prepare_data.py` — generates `remotion/data/{intro,vdata,color}.json`, validation images and arrays, sample cell RGB values.
- `scripts/build_equations.py` — renders LaTeX equations to vector SVGs in `public/eq/` using pdflatex/dvisvgm.
- `scripts/content_data.py` — authoritative source for English slide text, Persian subtitle cues, scene timings, video metadata.
- `scripts/build_subs.py` — renders Yas subtitle PNG strips, SRT files, timing JSON (`video1..4.json`), content Markdown.
- `scripts/render.sh` — one-command rebuild: data, equations, subtitles, then Remotion render + audio strip.
- `scripts/content/*.md` — generated readable per-video scripts (English slides + Persian cues with times).

### Configuration

There is no `package.json` inside the production project. It reuses `OpenMontage/remotion-composer` (Remotion 4.0.484, React 18.2, TypeScript 5.3). `remotion/node_modules` is a symlink to `../../../remotion-composer/node_modules`. TypeScript/Remotion config comes from the composer project (not copied; documented here).

### Content and subtitles

- `subtitles/*.fa.srt` — Persian SRT subtitles for the four videos.
- `remotion/data/video1..4.json` — timing/scene/cue JSON consumed by Remotion (`Timing` type).
- `scripts/content/*.md` — generated bilingual scripts.

### Assets

- `assets/fum-logo.png` and `public/fum-logo.png` — FUM logo used by `Branding`.
- `public/eq/*.svg` — 15 vector equation images rendered by `build_equations.py`.
- `assets/fonts/Yas.ttf` — Yas Persian font (NOT copied; see section 10).

### Generated data

- `remotion/data/video1..4.json` (small, copied) — timing, scenes, cues.
- `remotion/data/{intro,vdata,color}.json` (large, NOT copied) — training runs; reproducible via `prepare_data.py`.

## 6. Complete production pipeline (data preparation to final rendering)

1. Data generation: `python scripts/prepare_data.py`
   - Runs `som_course` and `som_instrumented` for V example, colour example, intro illustration.
   - Writes `remotion/data/vdata.json`, `remotion/data/color.json`, `remotion/data/intro.json`.
   - Writes validation outputs to `validation/`.
2. Equations: `python scripts/build_equations.py`
   - Renders 15 LaTeX equations to `public/eq/*.svg`.
3. Subtitles and timing: `python scripts/build_subs.py`
   - Reads `content_data.py` (`VIDEOS`).
   - Renders Yas subtitle PNG strips to `public/subs/videoN/cue_NN.png`.
   - Writes SRT to `subtitles/`, timing JSON to `remotion/data/videoN.json`, content Markdown to `scripts/content/`.
4. Rendering: `bash scripts/render.sh` (or `bash scripts/render.sh video1`)
   - Runs steps 1–3, then for each video:
     - `cd /home/.../OpenMontage/remotion-composer`
     - `npx remotion render <ENTRY> <Comp> <raw.mp4> --public-dir=<PUB> --codec=h264 --crf=20 --concurrency=4`
     - `ffmpeg -i raw -c:v copy -an exports/<slug>.mp4` (strips audio)
   - ENTRY = `som-v2/remotion/index.tsx`; PUB = `som-v2/public`; exports = `som-v2/exports`.

Exact commands:

```
bash scripts/render.sh           # all four videos
bash scripts/render.sh video1    # single video
```

Direct render requires `remotion-composer/node_modules` (present in OpenMontage checkout).

## 7. Dependencies between Python scripts, generated JSON, Remotion components, subtitles, and rendered videos

- `content_data.py` is the authoritative source for clip text/subtitle cues and scene timings.
- `build_subs.py` consumes `content_data.py` and produces: subtitle PNGs (`public/subs/`), SRTs (`subtitles/`), timing JSON (`remotion/data/videoN.json`), content Markdown (`scripts/content/`).
- `prepare_data.py` consumes `common_som.py` and produces: `remotion/data/{intro,vdata,color}.json` and `validation/` outputs.
- `build_equations.py` produces `public/eq/*.svg`.
- `Root.tsx` imports `video1..4.json` (timing) and `intro.json`/`vdata.json`/`color.json` (data).
- `VideoFrame.tsx` consumes a `Timing` object and renders scenes from `sceneMap`.
- Scene files import data JSON directly (`IntroScenes` → `vdata.json`, `color.json`; `PythonScenes` → `color.json`).
- `SubtitleStrip` renders PNG files referenced by cue `file` field (e.g. `subs/video1/cue_01.png`).
- `Eq` renders SVG files from `public/eq/` via `staticFile`.
- `Branding` renders `public/fum-logo.png`.
- Rendered videos: `exports/01..04-*.mp4` (H.264, 1920×1080, 30 fps, no audio).

## 8. Dependencies and runtime environment

- Python: OpenMontage `.venv` (`/home/.../OpenMontage/.venv/bin/python`).
- FFmpeg/ffprobe: `/home/.../OpenMontage/.local/bin/`.
- LaTeX: `/data/texlive/2026/bin/x86_64-linux` (pdflatex + dvisvgm).
- Node/Remotion: OpenMontage `remotion-composer` (Remotion 4.0.484).
- Python packages: numpy, matplotlib, Pillow (with Raqm for RTL), standard library.
- No credentials or secrets found in the production project.

## 9. Specific issues (reported, not fixed)

### 9.1 V-shaped example initial SOM chain (vertical vs horizontal)

- Location: `scripts/prepare_data.py`, lines defining `M0_v`:
  - `M0_v = np.c_[np.full(n_nodes, 0.55), np.linspace(-0.6, 0.6, n_nodes)]`
- This places the 20-node chain vertically in feature space (constant x=0.55, y from -0.6 to 0.6).
- Requested horizontal form: `M0_v = np.c_[np.linspace(0.0, 1.0, n_nodes), np.zeros(n_nodes)]`.
- The issue IS present in the actual production source.
- Note: `node_v = np.c_[np.arange(n_nodes), np.zeros(n_nodes)]` (chain order) is horizontal; only the weight vectors `M0_v` are vertical.

### 9.2 V-shaped data generation differs from course notebook

- Data: `rng = default_rng(2)`; `u = uniform(0,1,150)`; `side = integers(0,2,150)*2-1`; `Xv = c_[side*u, u] + normal(0,0.06,(150,2))`.
- This is the V with vertex at bottom, arms opening upward (coordinate u vertical along each arm).
- Training: `epochs=40, R0=2.0, seed=0`, 20 nodes, 6000 updates.
- The README notes the updated notebook no longer includes an explicit V training call; defaults are used. Final chain follows both arms but keeps one short bridging segment.

### 9.3 Introductory 2D mesh uses hard-radius neighbourhood

- Location: `remotion/scenes/IntroScenes.tsx` (lines ~294–295, 379, 433): uses `radiusCells` circle overlay with fixed radius; neighbours are computed in Python via hard threshold `((node - node[j])**2).sum(axis=1) <= r**2` (see `common_som.py`).
- The course notebook's second example uses a Gaussian neighbourhood. The intro visualization uses a hard-radius (top-hat) neighbourhood, which is the actual algorithm in `common_som.py`. So the "tangled mesh" is produced by the real algorithm, not a bug in rendering.
- The intro example uses 5×5 grid, 220 points, 35 epochs, R0=2.6, seed=0, hard-radius SOM (as implemented).

### 9.4 Subtitle strip taller than necessary

- Location: `scripts/build_subs.py`: `STRIP_W, STRIP_H = 1840, 196`; `FONT_SIZE = 44`; `LINE_H = 58`; `MAX_W = 1760`.
- `theme.ts`: `SUB_STRIP_H = 196`; `SUB_STRIP_Y = 837`; `SUB_TRAY_TOP = 790` (tray height 290 px).
- README states this is 53% taller than the old 128 px strip.
- All 117 Persian cues render as ≤2 lines; max line width 1742 px (verified previously). Font size unchanged per requirement.

### 9.5 English text and equations too small for mobile

- Location: `remotion/VideoFrame.tsx`: title `fontSize={38}`, subtitle `fontSize={21}`.
- Location: `remotion/lib.tsx` `Eq` uses `height` 42–94 px; `CodeView` default `fontSize=23`, `lineHeight=36`.
- Scene labels use 18–23 px. These are the current sizes; no change made.

### 9.6 Branding block needs to move down slightly

- Location: `remotion/lib.tsx` `Branding`: logo `x=26, y=10, width=78, height=101`; text `x=120` at `y=34/60/84`; font sizes 20/16/16.
- Identity block order (preserved): Ferdowsi University of Mashhad / Department of Computer Science / Mahmood Amintoosi.
- Move down by approximately the height of a capital "M" is requested but not implemented.

### 9.7 Slide numbering missing

- No slide-number rendering exists in `VideoFrame.tsx` or `lib.tsx`. `SceneInfo` has no slide index field. Not implemented.

## 10. Files excluded and why

- `exports/*.mp4` (4 files, ~37 MB) — final rendered videos; excluded as large generated artifacts.
- `remotion/node_modules` (symlink) — externally installed dependency; not part of source.
- `assets/fonts/Yas.ttf` (1 MB) — font; recorded here instead of copied. Filename: `Yas.ttf`; location: `assets/fonts/Yas.ttf`; usage: `build_subs.py` `FONT = ROOT / "assets" / "fonts" / "Yas.ttf"`, `FONT_SIZE = 44`, RTL Persian subtitle strips.
- `public/subs/videoN/cue_NN.png` (117 files, 6.4 MB) — rendered subtitle PNGs; reproducible via `build_subs.py`.
- `validation/*.png`, `validation/*.npy` (validation images/arrays) — generated artifacts; reproducible via `prepare_data.py`.
- `remotion/data/intro.json`, `vdata.json`, `color.json` (large generated data) — reproducible via `prepare_data.py`; excluded as large intermediate datasets. Note: scene files import `vdata.json` and `color.json` at build time.
- `scripts/__pycache__/` — Python cache.
- No credentials/tokens found; nothing sanitized.

## 11. Differences between actual production source and MFDS `video-production/som/scripts/`

Comparison of the 11 files present in both locations (`common_som.py`, `prepare_data.py`, `build_equations.py`, `build_subs.py`, `content_data.py`, `render.sh`, `content/*.md`):

- All 11 files are **byte-identical** between the production project and MFDS.
- The MFDS copy therefore already matches the authoritative production scripts.

What MFDS was **missing** before this snapshot (now added):

- All Remotion source (`remotion/`).
- Assets (`assets/fum-logo.png`, `public/fum-logo.png`, `public/eq/*.svg`).
- Subtitles (`subtitles/*.srt`).
- Validation sample (`validation/color_sample_cells.json`).
- Timing JSON (`remotion/data/video1..4.json`).
- Project documentation (`README.md`, `SYSTEM_PROMPT.md`).
- Audit report and snapshot directory itself.

## 12. Verification performed

- All copied files are text-readable source/config or valid small assets (PNG logo, SVG equations, JSON, SRT, Markdown, Python, TSX, shell).
- No excluded directory or large generated file was copied (checked: no `.mp4`, `.png` except the two logos, `.ttf`, `.npy`, `color.json`/`intro.json`/`vdata.json`, `__pycache__`, `node_modules`).
- Credential scan: no API keys, secrets, tokens, passwords, or private keys found in the production project.
- Referenced source files present: all Remotion source, scene files, Python scripts, content Markdown, subtitles, equation SVGs, logos, timing JSON, and one validation JSON.
- The snapshot does not overwrite `video-production/som/scripts/` (it lives under `video-production/audit/`).
- The audit document describes the collected files and pipeline.

## 13. Files that could not be included

- `assets/fonts/Yas.ttf` — font not copied; recorded (filename, location, usage) per task instructions.
- `exports/*.mp4` — large rendered videos; reproducible via `render.sh`.
- `public/subs/**/*.png` — rendered subtitle strips; reproducible via `build_subs.py`.
- `validation/*.png`, `*.npy` — generated validation artifacts; reproducible via `prepare_data.py`.
- `remotion/data/{intro,vdata,color}.json` — large generated training data; reproducible via `prepare_data.py`. Scene files import `vdata.json` and `color.json` at build time, so a full rebuild requires regenerating these first.
- `remotion/node_modules` — symlink to OpenMontage composer; not source.

## 14. Notes

- The production project has no Git history of its own; the OpenMontage commit hash above is recorded for traceability.
- No production files, videos, data, subtitles, or equations were modified by this task.
- No rendering was performed.
