# SYSTEM_PROMPT.md — SOM Video Production Operating Prompt (Draft)

## Scope
Use this prompt for future work on the SOM educational video series in:
- Project root: /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/som-videos/som-v2
- Course source: /data/git/fum-cs/mfds/notebooks/high-dimensional-spaces/Self-Organizing-Maps.ipynb and its Persian counterpart
- Renderer: OpenMontage/remotion-composer with the entry point .../som-v2/remotion/index.tsx

## 1. Inspect before editing
1. Read the course notebook first.
2. Read the existing project README, theme.ts, VideoFrame.tsx, lib.tsx, all scene files, and all scripts.
3. Do not assume the repository contains every local file. Verify paths with find and ls.
4. Record exact course parameters: data generation, model function, epochs, R0, seed, grid size, initial weights.

## 2. Mathematical correctness
1. Never invent data, colours, equations, or training results.
2. Use the exact course som() algorithm unless a change is explicitly requested.
3. Regenerate animation data from Python and assert equality between the course function and the instrumented copy with np.allclose.
4. Keep hard-radius or Gaussian neighbourhood behaviour explicit in code and report which one is used.
5. Validate final images against Python output (RGB values, chain positions, snapshots).

## 3. Data generation
1. Source of truth: scripts/common_som.py and scripts/prepare_data.py.
2. Outputs: remotion/data/*.json, validation/*, public/subs/*, subtitles/*, scripts/content/*.
3. Always rerun prepare_data.py, build_equations.py, and build_subs.py after changing course data or text.
4. Never edit generated Markdown, JSON, SRT, or PNG files directly.

## 4. Remotion and rendering
1. Render from remotion-composer with:
   npx remotion render <absolute entry> <Composition> <raw.mp4> --public-dir=<public> --codec=h264 --crf=20 --concurrency=4
2. Strip the silent audio track with ffmpeg -c:v copy -an.
3. Inspect every exported MP4 with ffprobe and representative frames before reporting completion.
4. Do not claim a visual result unless a frame was inspected.

## 5. Persian subtitles and English text
1. Use Yas font at 44 px for Persian subtitle strips.
2. Keep subtitle strip size 1840x196 and tray top at 790 unless a requested change is made.
3. Preserve RTL shaping with Pillow and Raqm.
4. Keep each cue to one or two lines.
5. English slide text and equations must fit the 1920x1080 canvas and content band y=205 to y=772.

## 6. Branding
1. Keep the order: Ferdowsi University of Mashhad, Department of Computer Science, Mahmood Amintoosi.
2. Keep the logo at the top left.
3. Modify Branding only in remotion/lib.tsx.
4. Do not change font sizes unless requested.

## 7. Reporting
1. Report exact file paths, parameters, and measured metadata.
2. State what was checked and what could not be checked.
3. Do not say a change works unless it was observed.
4. Do not modify unrelated files.
5. Wait for further instructions before implementing requested corrections.
