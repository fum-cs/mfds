import sys, json
from pathlib import Path
PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJ / "scripts"))
from content_data import VIDEO
durations = json.loads((PROJ / "audio" / "durations.json").read_text(encoding="utf-8"))

scenes = VIDEO["scenes"]
new_scenes = []
t = 0.0
for sc in scenes:
    sid = sc["id"]
    old_start = sc["start"]; old_end = sc["end"]
    old_dur = old_end - old_start
    audio_dur = durations.get(sid, 0.0)
    pause_after = sc.get("pause_after", 0.8)
    new_dur = audio_dur + pause_after
    new_start = round(t, 2)
    new_end = round(t + new_dur, 2)
    factor = audio_dur / old_dur if old_dur > 0 and audio_dur > 0 else 0.0
    new_cues = []
    for (a, b, text) in sc.get("cues", []):
        na = new_start + (a - old_start) * factor
        nb = new_start + (b - old_start) * factor
        na = max(new_start, min(new_start + audio_dur - 0.1, na))
        nb = max(na + 0.1, min(new_start + audio_dur, nb))
        new_cues.append((round(na, 2), round(nb, 2), text))
    new_cues_fa = []
    for (a, b, text) in sc.get("cues_fa", []):
        na = new_start + (a - old_start) * factor
        nb = new_start + (b - old_start) * factor
        na = max(new_start, min(new_start + audio_dur - 0.1, na))
        nb = max(na + 0.1, min(new_start + audio_dur, nb))
        new_cues_fa.append((round(na, 2), round(nb, 2), text))
    new_scenes.append({
        "id": sid, "start": new_start, "end": new_end,
        "pause_after": pause_after, "slide": sc["slide"],
        "cues": new_cues, "cues_fa": new_cues_fa,
    })
    t = new_end

VIDEO["scenes"] = new_scenes
src = (PROJ / "scripts" / "content_data.py").read_text(encoding="utf-8")
start_marker = '    "scenes": ['
i = src.index(start_marker)
end_marker = '],\n}\n'
j = src.rindex(end_marker) + len('],\n')
lines = ['    "scenes": [']
for sc in new_scenes:
    lines.append("        {")
    lines.append(f'            "id": {sc["id"]!r}, "start": {sc["start"]}, "end": {sc["end"]}, "pause_after": {sc["pause_after"]},')
    lines.append(f'            "slide": {sc["slide"]!r},')
    cues_str = ",\n".join(f'                ({a}, {b}, {text!r})' for (a, b, text) in sc["cues"])
    lines.append(f'            "cues": [\n{cues_str}\n            ],')
    cues_fa_str = ",\n".join(f'                ({a}, {b}, {text!r})' for (a, b, text) in sc["cues_fa"])
    lines.append(f'            "cues_fa": [\n{cues_fa_str}\n            ],')
    lines.append("        },")
lines.append("    ],")
new_block = "\n".join(lines) + "\n"
src_new = src[:i] + new_block + src[j:]
(PROJ / "scripts" / "content_data.py").write_text(src_new, encoding="utf-8")
print("new total:", new_scenes[-1]["end"])
print("scenes:", len(new_scenes))
# validate cue intervals
for sc in new_scenes:
    for (a,b,_) in sc["cues"] + sc["cues_fa"]:
        assert sc["start"] <= a < b <= sc["end"], (sc["id"], a, b)
print("cue interval validation OK")
