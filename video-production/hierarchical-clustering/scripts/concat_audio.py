import json, os, glob
from pathlib import Path
import numpy as np
import soundfile as sf

proj = Path("/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/hierarchical-clustering-videos/hc-v2")
scenes_dir = proj / "audio" / "scenes"
files = sorted(scenes_dir.glob("scene_*.wav"))
print("files:", len(files))
# read first to get sr
w0, sr = sf.read(str(files[0]))
parts = []
gap = np.zeros(int(0.4 * sr), dtype=np.float32)
for f in files:
    w, sr2 = sf.read(str(f))
    assert sr2 == sr
    parts.append(w.astype(np.float32))
    parts.append(gap.copy())
# remove last gap
if parts: parts.pop()
final = np.concatenate(parts)
# pad to video duration 290.6s
target = int(290.6 * sr)
if final.shape[0] < target:
    final = np.concatenate([final, np.zeros(target - final.shape[0], dtype=np.float32)])
out = proj / "audio" / "narration.wav"
sf.write(str(out), final, sr, subtype="FLOAT")
print("duration", final.shape[0]/sr, "sr", sr)
