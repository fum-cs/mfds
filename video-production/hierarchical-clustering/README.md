# Hierarchical Clustering Educational Video

Persian voice-over instructional video for the Hierarchical Clustering section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb` and `Image-Clustering.ipynb`.
- Format: 1920x1080, 30 fps, H.264, AAC Persian narration.
- Duration: 290.6 s.

## Build

Rendered outputs live in the local production workspace:
`/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/hierarchical-clustering-videos/hc-v2/`.

```bash
cd /home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/hierarchical-clustering-videos/hc-v2
bash scripts/render.sh
python3 scripts/tts_generate.py   # requires chatterbox venv + LD_LIBRARY_PATH
python3 scripts/concat_audio.py
# mux audio
ffmpeg -i exports/01-hierarchical-clustering.mp4 -i audio/narration.wav -c:v copy -c:a aac -b:a 128k -shortest exports/01-hierarchical-clustering.mp4
```
