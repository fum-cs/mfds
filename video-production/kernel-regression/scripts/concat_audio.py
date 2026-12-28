import json
from pathlib import Path
import numpy as np
import soundfile as sf
import sys

PROJ = Path(__file__).resolve().parents[1]
scenes_dir = PROJ / "audio" / "scenes"
files = sorted(scenes_dir.glob("scene_*.wav"))
print("files:", len(files))
w0, sr = sf.read(str(files[0]))
parts = []
gap = np.zeros(int(0.4 * sr), dtype=np.float32)
for f in files:
    w, sr2 = sf.read(str(f))
    assert sr2 == sr
    parts.append(w.astype(np.float32))
    parts.append(gap.copy())
if parts: parts.pop()
final = np.concatenate(parts)
sys.path.insert(0, str(PROJ / "scripts"))
from content_data import VIDEO
target = int(VIDEO["scenes"][-1]["end"] * sr)
if final.shape[0] < target:
    final = np.concatenate([final, np.zeros(target - final.shape[0], dtype=np.float32)])
out = PROJ / "audio" / "narration.wav"
sf.write(str(out), final, sr, subtype="FLOAT")
print("duration", final.shape[0] / sr, "sr", sr)
