"""Build Persian subtitle strips (Yas font), SRT files, timing props and the
human-readable bilingual scripts from content_data.py."""
from __future__ import annotations
import json
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from content_data import VIDEOS

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "assets" / "fonts" / "Yas.ttf"
PUB_SUBS = ROOT / "public" / "subs"
SUBS_OUT = ROOT / "subtitles"
REM_DATA = ROOT / "remotion" / "data"
CONTENT_OUT = ROOT / "scripts" / "content"
for d in (PUB_SUBS, SUBS_OUT, REM_DATA, CONTENT_OUT):
    d.mkdir(parents=True, exist_ok=True)

FPS = 30
STRIP_W, STRIP_H = 1840, 196          # 53% taller than the old 128 px strip
SS = 2
FONT_SIZE = 44
LINE_H = 58
MAX_W = 1760
RIGHT_INSET = 44
INK = (20, 23, 26, 255)
STROKE = (255, 255, 255, 240)


def wrap_rtl(text: str, font, draw, max_w: float) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        width = draw.textlength(trial, font=font, direction="rtl", language="fa")
        if width <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_strip(text: str, out: Path) -> int:
    W, H = STRIP_W * SS, STRIP_H * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(str(FONT), FONT_SIZE * SS)
    lines = wrap_rtl(text, font, draw, MAX_W * SS)
    if len(lines) > 2:
        # rebalance into two lines if it barely overflows
        words = text.split()
        mid = len(words) // 2
        lines = [" ".join(words[:mid]), " ".join(words[mid:])]
    total_h = len(lines) * LINE_H * SS
    y = (H - total_h) / 2
    for line in lines:
        draw.text(
            (W - RIGHT_INSET * SS, y + (LINE_H * SS) / 2),
            line, font=font, fill=INK, anchor="rm",
            direction="rtl", language="fa",
            stroke_width=2 * SS, stroke_fill=STROKE,
        )
        y += LINE_H * SS
    img = img.resize((STRIP_W, STRIP_H), Image.LANCZOS)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return len(lines)


def srt_ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    summary = {}
    for v in VIDEOS:
        key = v["key"]
        total = v["scenes"][-1]["end"]
        cues = []
        srt = []
        md = [f"# {v['title_en']} ({v['filename']})", ""]
        n = 0
        for sc in v["scenes"]:
            md.append(f"## Scene `{sc['id']}` ({sc['start']}–{sc['end']} s)")
            md.append("")
            md.append("**English slide text**")
            md.append("")
            for line in sc["slide"]:
                md.append(f"- {line}")
            md.append("")
            md.append("**Persian subtitles**")
            md.append("")
            for (a, b, text) in sc["cues"]:
                n += 1
                if not (sc["start"] <= a < b <= sc["end"]):
                    raise ValueError(f"{key} {sc['id']}: cue {n} outside scene bounds ({a}-{b})")
                png = PUB_SUBS / key / f"cue_{n:02d}.png"
                nlines = render_strip(text, png)
                if nlines > 2:
                    raise ValueError(f"{key} cue {n}: more than 2 lines: {text}")
                cues.append({
                    "id": f"cue-{n:02d}", "scene": sc["id"],
                    "from": round(a * FPS), "to": round(b * FPS),
                    "start": a, "end": b,
                    "file": f"subs/{key}/cue_{n:02d}.png",
                    "text": text,
                })
                srt.append(f"{n}\n{srt_ts(a)} --> {srt_ts(b)}\n{text}\n")
                md.append(f"- `{a:05.1f}–{b:05.1f}` {text}")
            md.append("")
        # scene boundaries in frames
        scenes = []
        for sc in v["scenes"]:
            scenes.append({
                "id": sc["id"], "start": sc["start"], "end": sc["end"],
                "from": round(sc["start"] * FPS), "to": round(sc["end"] * FPS),
                "slide": sc["slide"],
            })
        props = {
            "key": key, "comp": v["comp"], "filename": v["filename"],
            "title_en": v["title_en"], "fps": FPS,
            "totalSeconds": total, "durationInFrames": round(total * FPS),
            "scenes": scenes, "cues": cues,
        }
        (REM_DATA / f"{key}.json").write_text(json.dumps(props, ensure_ascii=False, indent=1), encoding="utf-8")
        (SUBS_OUT / f"{v['filename']}.fa.srt").write_text("\n".join(srt), encoding="utf-8")
        (CONTENT_OUT / f"{v['filename']}.md").write_text("\n".join(md), encoding="utf-8")
        summary[key] = {"total": total, "cues": n, "scenes": len(scenes)}
        print(f"{key}: {total}s, {len(scenes)} scenes, {n} cues")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
