# Hierarchical Clustering Educational Video

Silent instructional video for the Hierarchical Clustering section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb`.
- On-screen content is in English; subtitles are in Persian.
- No narration or audio; no music or sound effects.
- Format: 1920x1080, 30 fps, H.264. Silent version has no audio stream.
- Duration: determined by scene timing (approx. 6 minutes).

## Final scene order

1. title
2. motivation
3. paradigms
4. section_agglomerative
5. dendrogram
6. linkage (merged: single, complete, group-average linkage)
7. sixobs
8. sixobs_title_complete
9. sixobs_complete
10. sixobs_linkage
11. zmatrices
12. bridge
13. section_divisive
14. divisive_topdown (nine-image comparison)
15. divisive_baseline (K-means with K=2)
16. divisive_ms (Macnaughton-Smith)
17. divisive_example
18. advantages
19. summary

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

# 1. Generate diagrams, subtitles, timing props
$PYTHON scripts/prepare_data.py
$PYTHON scripts/build_subs.py

# 2. Render silent video
bash scripts/render.sh
```

`scripts/render.sh` runs diagram generation and thumbnail extraction.

## Nine-image comparison

Slide 15 compares agglomerative (average linkage) and divisive (Macnaughton-Smith)
on the same nine photographs (three flowers, three oceans, three tigers) from
`notebooks/high-dimensional-spaces/Image-Clustering.ipynb`, using the same
24-dimensional normalized CIELAB colour histograms and Euclidean distance matrix.
Cluster assignments are produced by the actual algorithms, not hand-drawn.

## Persian subtitle pipeline

- Authoritative source: `scripts/content_data.py` (`cues` English, `cues_fa` Persian).
- `scripts/build_subs.py` generates Persian subtitle strips (Yas.ttf, RTL), SRT,
  Remotion timing JSON, content Markdown.
- `scripts/retime_scenes.py` preserves both `cues` and `cues_fa`.
- Fixed 100 px subtitle strip; no shrinking.

## Outputs
- `exports/01-hierarchical-clustering-silent.mp4` (no audio stream)

## Optional male English voiceover policy

If an English voiceover is generated in a future version:
- Use a clearly male English voice.
- Inspect available local voice models and verify with a short sample.
- Keep the model path configurable through `PIPER_MODEL`.
- Do not add Persian narration.
- Document the selected male voice model in this README.

## Environment variables
- `OPENMONTAGE_HOME`: OpenMontage installation directory.
- `PYTHON`: Python interpreter with the required packages.
- `FFMPEG`, `FFPROBE`: ffmpeg/ffprobe binaries.
- `PIPER_MODEL`: Piper English voice model path (not used in the silent build).
<!-- build 0 -->