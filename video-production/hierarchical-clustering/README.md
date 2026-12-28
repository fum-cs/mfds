# Hierarchical Clustering Educational Video

English voice-over instructional video for the Hierarchical Clustering section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb`.
- Format: 1920x1080, 30 fps, H.264. Narrated version has AAC English audio; silent version has no audio stream.
- Duration: determined by TTS retime (approx. 5-6 minutes).

## Build

Rendered outputs live in the local production workspace:
`/data/git/openmontage-video-migration/hierarchical-clustering-videos/hc-v2/`.

Set `OPENMONTAGE_HOME` if OpenMontage is installed elsewhere. The default is `/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage`.

```bash
cd /data/git/openmontage-video-migration/hierarchical-clustering-videos/hc-v2
bash scripts/render.sh
python3 scripts/tts_generate.py
python3 scripts/retime_scenes.py
python3 scripts/build_subs.py
python3 scripts/concat_audio.py
bash scripts/render.sh
```

## Outputs
- `exports/01-hierarchical-clustering-silent.mp4`
- `exports/01-hierarchical-clustering-en.mp4`