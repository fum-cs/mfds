import json
from pathlib import Path
import numpy as np
import soundfile as sf
import sys

PROJ = Path(__file__).resolve().parents[1]
scenes_dir = PROJ / "audio" / "scenes"
sys.path.insert(0, str(PROJ / "scripts"))
from content_data import VIDEO

scenes = VIDEO["scenes"]
files = [scenes_dir / f"scene_{i + 1:02d}_{sc['id']}.wav" for i, sc in enumerate(scenes)]
for f in files:
    if not f.exists():
        raise FileNotFoundError(f)

w0, sr = sf.read(str(files[0]))
parts = []
# Build the full narration timeline by placing each scene's audio at its
# scene start (taken from content_data). Silence fills the gaps, including
# the pause_after of each scene, so narration never drifts.
total_seconds = scenes[-1]["end"]
# Pad audio slightly beyond the video duration so muxing with -shortest
# never trims the final video frame.
total_samples = int(np.ceil(total_seconds * sr)) + int(0.5 * sr)
final = np.zeros(total_samples, dtype=np.float32)
for sc, f in zip(scenes, files):
    audio, sr2 = sf.read(str(f))
    assert sr2 == sr
    audio = audio.astype(np.float32)
    start_idx = int(round(sc["start"] * sr))
    end_idx = start_idx + len(audio)
    if end_idx > total_samples:
        # Pad defensively; should not happen when timings are consistent.
        final = np.concatenate([final, np.zeros(end_idx - total_samples, dtype=np.float32)])
        total_samples = final.shape[0]
    final[start_idx:start_idx + len(audio)] = audio

out = PROJ / "audio" / "narration.wav"
sf.write(str(out), final, sr, subtype="FLOAT")
print("duration", final.shape[0] / sr, "sr", sr)
print("target  ", total_seconds)

# build 0
