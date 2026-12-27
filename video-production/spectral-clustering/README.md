# Spectral Clustering: From Graphs to Eigenvectors

Persian voice-over instructional video for the Spectral Clustering section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/Spectral-Clustering.ipynb` (and the Persian notebook).
- Format: 1920x1080, 30 fps, H.264.
- Versions: narrated (`01-spectral-clustering-fa.mp4`) and silent (`01-spectral-clustering-silent.mp4`).
- Narrated duration: 362.09 s.

## Build

Rendered outputs live in the local production workspace:
`/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/spectral-clustering-videos/sc-v1/`.

```bash
cd /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/spectral-clustering-videos/sc-v1
# 1. Diagrams
/home/mahmood/miniconda3/bin/python scripts/gen_diagrams.py
# TTS (Chatterbox Farsi, male foreign voice sample)
LD_LIBRARY_PATH=/data/python-envs/pytorch/lib/python3.12/site-packages/nvidia/cu13/lib \
  /home/m.amintoosi@SAD.UM.AC.IR/persian-tts-pronunciation-benchmark/venvs/chatterbox-tts/bin/python \
  scripts/tts_generate.py
# 2. Retiming from real audio durations
/home/mahmood/miniconda3/bin/python scripts/retime_scenes.py
# 3. Subtitles, timing JSON, SRT, narration scripts
/home/mahmood/miniconda3/bin/python scripts/build_subs.py
# 4. Concatenate per-scene audio
LD_LIBRARY_PATH=/data/python-envs/pytorch/lib/python3.12/site-packages/nvidia/cu13/lib \
  /home/m.amintoosi@SAD.UM.AC.IR/persian-tts-pronunciation-benchmark/venvs/chatterbox-tts/bin/python \
  scripts/concat_audio.py
# 5. Render both MP4 versions (silent + narrated)
bash scripts/render.sh
```

`render.sh` renders the silent MP4 first, then muxes `audio/narration.wav` into the narrated MP4, so both versions share an identical visual timeline.
```