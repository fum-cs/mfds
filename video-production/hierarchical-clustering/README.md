# Hierarchical Clustering Educational Video

Instructional video for the Hierarchical Clustering section of MFDS.

- Source of truth: `notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb`.
- On-screen content is in English; subtitles are in Persian (RTL).
- Final version includes English male narration. A silent version is also produced.
- Format: 1920x1080, 30 fps, H.264. Narrated version has an AAC audio stream.
- Duration: determined by scene timing (approx. 6 minutes 11 seconds).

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

## Environment

Set these variables (adjust to your machine):

```bash
export OPENMONTAGE_HOME=/path/to/OpenMontage
export PYTHON=$OPENMONTAGE_HOME/.venv/bin/python
export FFMPEG=$OPENMONTAGE_HOME/.local/bin/ffmpeg
export FFPROBE=$OPENMONTAGE_HOME/.local/bin/ffprobe
```

Dependencies: Python 3.12, Remotion CLI, ffmpeg/ffprobe, Piper TTS (male English model), and the Python packages used by the scripts (`numpy`, `soundfile`, `Pillow`).

## 1. Prepare data

```bash
cd video-production/hierarchical-clustering
$PYTHON scripts/prepare_data.py
$PYTHON scripts/build_subs.py
```

## 2. Generate narration audio

Narration text source: `scripts/narration/01-hierarchical-clustering.en.md` (also `scripts/content_data.py`).

Voice: Piper TTS, male English model `en_US-ryan-medium` (American English).

```bash
export PIPER_MODEL=/path/to/models/en_US-ryan-medium.onnx
$PYTHON scripts/tts_generate.py
$PYTHON scripts/concat_audio.py
```

Outputs: `audio/scenes/scene_*.wav`, `audio/durations.json`, `audio/narration.wav`.

Audio generation documentation:
- Tool: Piper TTS (`piper-tts`), invoked via `PiperVoice` in `scripts/tts_generate.py`.
- Voice/model: `en_US-ryan-medium.onnx` (male, US English, medium quality).
- Config: `PIPER_MODEL` env var (default path in script).
- Processing: each scene's text is split into sentences and synthesized; 0.25 s pauses are inserted between pieces; silent scenes produce empty WAV files.
- Synchronization: `scripts/concat_audio.py` places each scene audio at its scene start time from `content_data.py` and pads with silence, including `pause_after`.
- Regeneration: rerun `tts_generate.py` then `concat_audio.py`. Do not commit the large model weights; keep only scripts and the narration source.

## 3. Render the video

```bash
bash scripts/render.sh
```

`render.sh` runs data preparation, subtitle generation, Remotion rendering, and (if `audio/narration.wav` exists) muxes the narration into `exports/01-hierarchical-clustering-en.mp4`. It also keeps `exports/01-hierarchical-clustering-silent.mp4`.

## 4. Validate

```bash
$FFPROBE -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate \
  -show_entries format=duration,size -of default=nw=1 exports/01-hierarchical-clustering-en.mp4
```

Expected: 1920x1080, 30 fps, H.264 video, AAC audio, duration ~371 s.

## Outputs

- `exports/01-hierarchical-clustering-silent.mp4` (no audio stream)
- `exports/01-hierarchical-clustering-en.mp4` (narrated)

## Nine-image comparison

Slide 14 compares agglomerative (average linkage) and divisive (Macnaughton-Smith)
on the same nine photographs (three flowers, three oceans, three tigers), using the
same 24-dimensional normalized CIELAB colour histograms and Euclidean distance matrix.
Cluster assignments are produced by the actual algorithms, not hand-drawn.

## Persian subtitle pipeline

- Authoritative source: `scripts/content_data.py` (`cues` English, `cues_fa` Persian).
- `scripts/build_subs.py` generates Persian subtitle strips (Yas.ttf, RTL), SRT,
  Remotion timing JSON, content Markdown.
- `scripts/retime_scenes.py` preserves both `cues` and `cues_fa`.
- Fixed 100 px subtitle strip; no shrinking.

## Narration script

- Source: `scripts/narration/01-hierarchical-clustering.en.md`
- Deliverable copy: `deliverables/01-hierarchical-clustering/narration-en.md`

## Environment variables

- `OPENMONTAGE_HOME`: OpenMontage installation directory.
- `PYTHON`: Python interpreter with required packages.
- `FFMPEG`, `FFPROBE`: ffmpeg/ffprobe binaries.
- `PIPER_MODEL`: Piper English voice model path.
