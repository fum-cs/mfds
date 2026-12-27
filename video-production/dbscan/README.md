# DBSCAN: Density-Based Clustering with Noise Detection

Persian voice-over instructional video for the DBSCAN section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/DBSCAN.ipynb`.
- Format: 1920x1080, 30 fps, H.264.
- Versions: narrated (`01-dbscan-density-based-clustering-fa.mp4`) and silent (`01-dbscan-density-based-clustering-silent.mp4`).
- Narrated duration: 263.1 s.

## Build

Rendered outputs live in the local production workspace:
`/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/dbscan-videos/db-v1/`.

```bash
cd /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/dbscan-videos/db-v1
bash scripts/render.sh
/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/.venv/bin/python scripts/tts_generate.py
/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/.venv/bin/python scripts/retime_scenes.py
/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/.venv/bin/python scripts/build_subs.py
/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/.venv/bin/python scripts/concat_audio.py
# mux audio into the narrated MP4
```
