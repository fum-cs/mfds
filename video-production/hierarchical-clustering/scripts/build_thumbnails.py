"""Extract one representative frame from each rendered video as its thumbnail."""
from __future__ import annotations
import os
import subprocess
from pathlib import Path

from content_data import VIDEOS

ROOT = Path(__file__).resolve().parents[1]
OM = Path(os.environ.get("OPENMONTAGE_HOME", "/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage"))
FF = OM / ".local" / "bin" / "ffmpeg"
EXPORTS = ROOT / "exports"
DELIV = ROOT / "deliverables"

for v in VIDEOS:
    mp4 = EXPORTS / f"{v['filename']}.mp4"
    if not mp4.exists():
        print(f"skip {v['filename']} (not rendered yet)")
        continue
    out = DELIV / v["filename"] / "thumbnail.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [str(FF), "-y", "-loglevel", "error", "-ss", str(v["thumb_time"]),
         "-i", str(mp4), "-frames:v", "1", str(out)],
        check=True,
    )
    print(f"thumbnail {out}")
