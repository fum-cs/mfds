import sys, json, re
from pathlib import Path
proj = Path("/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/hierarchical-clustering-videos/hc-v2")
sys.path.insert(0, str(proj/"scripts"))
from content_data import VIDEO
durations = json.loads((proj/"audio"/"durations.json").read_text(encoding="utf-8"))

# compute new timings
scenes = VIDEO["scenes"]
new_scenes = []
t = 0.0
for sc in scenes:
    sid = sc["id"]
    old_start = sc["start"]; old_end = sc["end"]
    old_dur = old_end - old_start
    audio_dur = durations[sid]
    new_dur = audio_dur + 1.5  # small buffer
    new_start = round(t, 2)
    new_end = round(t + new_dur, 2)
    factor = new_dur / old_dur if old_dur > 0 else 1.0
    new_cues = []
    for (a, b, text) in sc["cues"]:
        na = new_start + (a - old_start) * factor
        nb = new_start + (b - old_start) * factor
        # clamp
        na = max(new_start, min(new_end - 0.1, na))
        nb = max(na + 0.1, min(new_end, nb))
        new_cues.append((round(na, 2), round(nb, 2), text))
    new_scenes.append({
        "id": sid, "start": new_start, "end": new_end,
        "slide": sc["slide"], "cues": new_cues,
    })
    t = new_end

VIDEO["scenes"] = new_scenes

# now rewrite content_data.py scenes block
src = (proj/"scripts"/"content_data.py").read_text(encoding="utf-8")
# find scenes list in file
start_marker = '    "scenes": ['
i = src.index(start_marker)
# find the end: the matching of top-level scenes list closes before VIDEOS = 
# We'll replace from start_marker to the line that is '],\n}' (end of VIDEO dict)
end_marker = '],\n}\n'
j = src.rindex(end_marker) + len('],\n')
# build new scenes python literal
import pprint
# construct text
lines = ['    "scenes": [']
for sc in new_scenes:
    lines.append("        {")
    lines.append(f'            "id": {sc["id"]!r}, "start": {sc["start"]}, "end": {sc["end"]},')
    lines.append(f'            "slide": {sc["slide"]!r},')
    cues_str = ",\n".join(f'                ({a}, {b}, {text!r})' for (a,b,text) in sc["cues"])
    lines.append(f'            "cues": [\n{cues_str}\n            ],')
    lines.append("        },")
lines.append("    ],")
new_block = "\n".join(lines) + "\n"
src_new = src[:i] + new_block + src[j:]
# also update total? VIDEOS uses scenes[-1]["end"] in build_subs as total. Fine.
(proj/"scripts"/"content_data.py").write_text(src_new, encoding="utf-8")
print("new total:", new_scenes[-1]["end"])
print("scenes:", len(new_scenes))
