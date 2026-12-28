# Hierarchical Clustering Educational Video

Silent instructional video for the Hierarchical Clustering section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb`.
- On-screen content is in English; subtitles are in Persian.
- No narration or audio; no music or sound effects.
- Format: 1920x1080, 30 fps, H.264. Silent version has no audio stream.
- Duration: determined by scene timing (approx. 6 minutes).

## Build

Rendered outputs live in the local production workspace:
`/data/git/openmontage-video-migration/hierarchical-clustering-videos/hc-v2/`.

Set `OPENMONTAGE_HOME` if OpenMontage is installed elsewhere. The default is `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage`.

```bash
cd /data/git/openmontage-video-migration/hierarchical-clustering-videos/hc-v2
export OPENMONTAGE_HOME=/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage
export PYTHON=$OPENMONTAGE_HOME/.venv/bin/python
export FFMPEG=$OPENMONTAGE_HOME/.local/bin/ffmpeg
export FFPROBE=$OPENMONTAGE_HOME/.local/bin/ffprobe

# 1. Generate TTS audio and durations
$PYTHON scripts/tts_generate.py

# 2. Retime scenes from actual audio durations
$PYTHON scripts/retime_scenes.py

# 3. Build subtitles, timing props, and narration scripts
$PYTHON scripts/build_subs.py

# 4. Concatenate scene audio into one narration track
$PYTHON scripts/concat_audio.py

# 5. Render silent video and mux narration
bash scripts/render.sh
```

`scripts/render.sh` also runs diagram generation and thumbnail extraction.

## Outputs
- `exports/01-hierarchical-clustering-silent.mp4`

## Environment variables
- `OPENMONTAGE_HOME`: OpenMontage installation directory.
- `PYTHON`: Python interpreter with the required packages.
- `FFMPEG`, `FFPROBE`: ffmpeg/ffprobe binaries.
- `PIPER_MODEL`: Piper English voice model path (not used in the silent build).
<!-- build 0 -->
