# SOM video revision and narration report

Date: 22 December 2026.
Workspace: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2`.
Repository updated: `/data/git/fum-cs/mfds` (branch `main`).

## 1. Scope and sources

This report records the revision of the five SOM instructional videos, the addition of complete English and Persian narration scripts, and the 1080p versus 720p comparison for Video 01. The notebooks were not modified. The current English notebook is the authority for parameters, code and results. The Persian notebook is used only for Persian terminology and depth.

The five rendered videos are:

- `exports/01-som-fundamentals-v-example.mp4` — SOM Fundamentals and the V-Shaped Example (289 s).
- `exports/02-som-python-v-example.mp4` — Python Implementation of the V-Shaped SOM (215 s).
- `exports/03-som-2d-gaussian-mesh.mp4` — Two-Dimensional SOM and the Gaussian Neighbourhood (217 s).
- `exports/04-som-python-2d-example.mp4` — Python Implementation of the Two-Dimensional SOM (191 s).
- `exports/05-som-colour-organization.mp4` — Colour Organization with a Two-Dimensional SOM (199 s).

## 2. Corrections applied

### Video 01 — SOM Fundamentals and the V-Shaped Example

- Added a new `intro` scene from 7 s to 29 s. It states that SOM is unsupervised, was introduced by Teuvo Kohonen in the early 1980s, and is used for high-dimensional organization, neighbourhood preservation, exploratory data analysis, pattern organization and visualization.
- The V example now uses 150 observations, an 11-node one-dimensional chain, and `M0_v = (linspace(0,1,11)-0.5, 0.5)`, i.e. a horizontal chain at height 0.5.
- The data is an upright V with Gaussian noise 0.05.
- The main result uses `seed=0`.
- The map space is labelled clearly as a one-dimensional chain.
- Added a new `v-compare` scene from 273 s to 289 s. It shows the same data with a different random visit order and a visible fold near the vertex. The scene is described as another run with a different random visit order. The word "seed" is not used on screen, in subtitles, or in narration.
- Removed unnecessary seed, notebook, lesson and course references from the slide text, narration and metadata.
- Final timing: 289 s, 12 scenes, 50 subtitle cues.

### Video 02 — Python Implementation of the V-Shaped SOM

- Removed the training-seed sentence.
- Slide 3 now distinguishes `Xv` and `M0_v` (both in one two-dimensional feature space) from `node_v` (the fixed one-dimensional map topology).
- The code panel uses 11 nodes, noise 0.05, and `M0_v = np.c_[np.linspace(0,1,11)-0.5, np.full(11,0.5)]`.
- The schedules equation is placed below the code panel without shrinking the code.
- The BMU code uses `M.length` rather than a hard-coded 20.
- Final timing: 215 s, 9 scenes, 34 subtitle cues.

### Videos 03 and 04 — Gaussian neighbourhood and Python implementation

- Mesh initialization is now `axis = np.linspace(0.4, 0.6, q)` in both videos. The old `[0.2, 0.8]` range is no longer used.
- The Gaussian neighbourhood is preserved: `h = exp(-||r_j-r_c||^2/(2*sigma^2))`.
- The schedules, code labels and snapshots were aligned to the final run.
- Video 03 Gaussian-neighbourhood layout was corrected after final-frame inspection. The equation, the hard-radius comparison, the feature-space plot and the update notes no longer overlap.
- Final timings: Video 03 217 s, 8 scenes, 35 cues; Video 04 191 s, 8 scenes, 32 cues.

### Video 05 — Colour organization

- Replaced the seed sentence with: "In this example, we generate 500 RGB color samples uniformly from the unit cube."
- Removed notebook and seed references.
- The final map uses `C.reshape(12,12,3)` with nearest-neighbour display.
- Final timing: 199 s, 8 scenes, 34 subtitle cues.

### Global wording

- Removed unnecessary "lesson", "notebook", "course" and "seed" references from video content and narration.
- Persian subtitles use Persian names for Greek letters (آلفا، سیگما، اپسیلون). Code variables stay exact (`M0_v`, `node_v`, `Xv`, `eps`, `r`, `R0`) and mathematical variables stay Latin (`x`, `y`, `m_k`, `j*`). No Greek characters were used in Persian subtitle text.
- Ambiguous inline formula text and negative signs were removed from Persian subtitles. Subtitles refer to the on-screen equation instead.

## 3. Exact final parameters

V-shaped example:
- 150 observations from seed 2, upright V, vertex at the bottom, Gaussian noise 0.05.
- `n_nodes = 11`.
- `node_v = np.arange(11)` (fixed one-dimensional map topology).
- `M0_v = np.c_[np.linspace(0, 1, 11) - 0.5, np.full(11, 0.5)]`.
- `som(Xv, M0_v, epochs=40, R0=2.0, seed=0, node=node_v, snapshots=[...])`.
- Hard-radius update. Total 6000 updates.
- Optional comparison: same data and parameters with `seed=10`.

Two-dimensional mesh:
- 220 uniform points in the unit square from seed 7.
- 5×5 grid (`q = 5`).
- `axis = np.linspace(0.4, 0.6, 5)`.
- `M0_mesh = np.array([[x, y] for y in axis for x in axis], dtype=float)`.
- `som_gaussian(X_mesh, M0_mesh, epochs=35, alpha0=0.35, alpha1=0.04, sigma0=2.5, sigma1=0.35, seed=0, snapshots=[...])`.
- Gaussian neighbourhood. Total 7700 updates.

Colour example:
- 500 RGB samples from seed 4.
- 12×12 map (`Q = 12`, 144 prototypes).
- `C0 = rng.uniform(0.0, 1.0, size=(144, 3))`.
- `som(colours, C0, epochs=30, R0=6.0, seed=0, node=node_c)`.
- Hard-radius update. Total 15000 updates.
- Display: `C.reshape(12, 12, 3)` with nearest-neighbour interpolation, origin lower.

All instrumented runs are checked against the plain course functions with `np.allclose` before data is written.

## 4. Seed 0 and seed 10 handling

- The main Video 01 result uses `seed=0`. This run produces a clean upright V with the chain in order.
- `prepare_data.py` also runs the same data and algorithm with `seed=10`. This run produces a visible twist and fold near the vertex.
- The alternate final positions are stored as `alt_final` in `vdata.json`.
- The optional comparison scene in Video 01 shows the main run and the alternate run side by side. It is described as "another run: a different random visit order".
- The words "seed", "seed 0" and "seed 10" do not appear in the video, subtitles or narration. The report states the technical detail because the notebooks and source code remain the authority.

## 5. Map space versus feature space

Video 02 slide 3 and its narration now make the distinction explicit:
- `node_v` is the fixed one-dimensional map topology with indices 0 to 10.
- `Xv` is the 150 observations in the two-dimensional feature space.
- `M0_v` is the initial prototypes in the same two-dimensional feature space.
- Map distance is measured on the one-dimensional chain. Feature-space distance is measured between prototypes and observations.

## 6. Gaussian neighbourhood confirmation

Videos 03 and 04 retain the Gaussian neighbourhood:
- `h = np.exp(-map_dist2 / (2.0 * sigma ** 2))`.
- The update rule is `M += (alpha * h)[:, None] * (x - M)`.
- The schedules are linear: `alpha` from 0.35 to 0.04 and `sigma` from 2.5 to 0.35 cells.
- The mesh initialization uses `np.linspace(0.4, 0.6, q)`.
- The final Video 03 frames show the Gaussian weights on the 5×5 map, the formula, the feature-space plot and the update notes without overlap.

## 7. Narration deliverables

Complete English and Persian narration scripts were generated for all five videos. They are not transcriptions of the slide text or subtitles.

Paths in the workspace:
- `scripts/narration/01-som-fundamentals.en.md` and `.fa.md`
- `scripts/narration/02-som-v-example-python.en.md` and `.fa.md`
- `scripts/narration/03-som-gaussian-mesh.en.md` and `.fa.md`
- `scripts/narration/04-som-2d-python.en.md` and `.fa.md`
- `scripts/narration/05-som-rgb-organization.en.md` and `.fa.md`
- `scripts/narration/README.md`

The same scripts also appear in:
- `deliverables/<slug>/narration-en.md`
- `deliverables/<slug>/subtitles.fa.srt`

Paths in the MFDS repository:
- `video-production/som/scripts/narration/` (11 files)
- `video-production/som/videos/<slug>/narration-en.md` and `narration-fa.md`

Format:
- Each file starts with video number, title, language and total duration.
- Each scene block gives scene number, scene id, on-screen title and approximate start and end time.
- The narration text under each block is the spoken explanation for that scene.
- Timings come from the same scene definitions used by Remotion.

Counts:
- Video 01: 12 scenes, 50 subtitle cues.
- Video 02: 9 scenes, 34 cues.
- Video 03: 8 scenes, 35 cues.
- Video 04: 8 scenes, 32 cues.
- Video 05: 8 scenes, 34 cues.
- Total: 45 scenes and 185 subtitle cues.

## 8. Subtitle and narration synchronization

- `scripts/video_data/v1.py` to `v5.py` are the source of scene ids, start and end times, slide text and Persian cues.
- `scripts/build_subs.py` validates that every scene has both an English and a Persian narration entry.
- `build_subs.py` checks scene continuity and writes the timing JSON used by Remotion.
- SRT files and narration Markdown files use the same scene times.
- Persian cues are single-line. The final check reported 185 cues, 0 two-line cues and a maximum width of 1443 px.
- No Greek characters appear in Persian subtitle text.
- Code variables and mathematical variables in Persian subtitles remain in Latin notation.
- Ambiguous inline formulas and negative-sign text were removed from Persian subtitles.

## 9. Video 01 comparison: 1080p versus 720p

Files:
- 1080p: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2/exports/01-som-fundamentals-1080p.mp4`
- 720p: `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2/exports/01-som-fundamentals-720p.mp4`

The 1080p file is a copy of the standard Video 01 export. The 720p file was rendered from the same Remotion composition with `--scale=0.6666666666666666`. It is a native scaled render, not a resize of the encoded 1080p file. The final ffmpeg step used `-c:v copy -an`.

ffprobe results:
- 1080p: H.264 High, 1920×1080, yuvj420p, 30/1 fps, 8670 frames, 289.000 s, 12,902,519 bytes, 357,163 bps, 0 audio streams.
- 720p: H.264 High, 1280×720, yuvj420p, 30/1 fps, 8670 frames, 289.000 s, 8,443,938 bytes, 233,742 bps, 0 audio streams.
- SHA-256 1080p: `a3406154606985c2f9782df00b368e911c1e30c736fb55ba2851910bfcf2f8a6`.
- SHA-256 720p: `0ebf154291d614771f0f1515e85d378027cd85421156173d639e3a59a55daa66`.

Visual quality assurance:
- Representative frames were extracted from both files at 15 s, 75 s, 170 s, 265 s and 286 s.
- Native 720p frames at 75 s and 286 s were also inspected directly.
- Both versions show the same content, timing and layout. Text, equations, code, plots and Persian subtitles remain readable at 1280×720.
- The 720p render was first attempted with `--scale=0.6666666667`. That value produced a height of 720.000000036 px and Remotion rejected it. The render was repeated with `--scale=0.6666666666666666`, which gives exact 1280×720 dimensions.

## 10. Commands used

Data and validation:
```bash
cd /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2
../../.venv/bin/python scripts/prepare_data.py
```

Subtitles, narration and metadata:
```bash
../../.venv/bin/python scripts/build_subs.py
```

Equations:
```bash
../../.venv/bin/python scripts/build_equations.py
```

Full render:
```bash
bash scripts/render.sh
```

Single video render:
```bash
bash scripts/render.sh video3
```

Video 01 only:
```bash
bash scripts/render.sh video1
```

Thumbnails:
```bash
../../.venv/bin/python scripts/build_thumbnails.py
```

Native 720p render:
```bash
npx remotion render remotion/index.tsx SomFundamentalsV /tmp/tmp.mp4 \
  --public-dir=public --codec=h264 --crf=20 --concurrency=4 \
  --scale=0.6666666666666666
ffmpeg -y -loglevel error -i /tmp/tmp.mp4 -c:v copy -an \
  exports/01-som-fundamentals-720p.mp4
```

Verification:
```bash
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,nb_frames -show_entries format=duration,size,bit_rate -of default=nw=1 exports/*.mp4
```

## 11. Limitations and commit status

- The videos are silent by design. No audio track is present. The narration scripts are prepared for a future voice-over.
- The videos were not played in full during this run. Quality assurance used sampled frames and contact sheets. Layout issues found in those samples were fixed and re-checked.
- The full subtitle set was checked by the layout report, but only sampled subtitle strips were viewed directly.
- Large MP4 files and large data files (`vdata.json`, `meshdata.json`, `color.json`) remain in the workspace and are not committed to MFDS.
- The OpenMontage workspace is not a git repository for these files, so no commit was made there. The source, deliverables, narration and report were mirrored into MFDS.
- The notebooks were not modified. The older MFDS report `video-production/agent-requests/SOM_VIDEO_PRODUCTION_REPORT.md` remains as historical context.

Commit and push:
- Base commit before this work: `726037e` (Implement five-video SOM series source and publication deliverables).
- Revision commit: `63feddb` (Revise five SOM videos, add bilingual narration scripts, and document 1080p/720p Video 01 comparison).
- Push status: pushed to `origin/main` (revision commit `63feddb` and the follow-up report update).
