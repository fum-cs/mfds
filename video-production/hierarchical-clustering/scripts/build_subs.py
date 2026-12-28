"""Build Persian subtitle strips, Persian SRT, timing props, and content docs."""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from content_data import VIDEOS

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "assets" / "fonts" / "Yas.ttf"
PUB_SUBS = ROOT / "public" / "subs" / "fa"
SUBS_OUT = ROOT / "subtitles"
REM_DATA = ROOT / "remotion" / "data"
CONTENT_OUT = ROOT / "scripts" / "content"
NARR_OUT = ROOT / "scripts" / "narration"
DELIV = ROOT / "deliverables"
for d in (PUB_SUBS, SUBS_OUT, REM_DATA, CONTENT_OUT, NARR_OUT, DELIV):
    d.mkdir(parents=True, exist_ok=True)

FPS = 30
STRIP_W, STRIP_H = 1840, 100
SS = 2
FONT_SIZE = 36
LINE_H = 44
MAX_W = 1760
RIGHT_INSET = 40
INK = (20, 23, 26, 255)
STROKE = (255, 255, 255, 240)


def wrap_rtl(text: str, font, draw, max_w: float) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip() if cur else w
        width = draw.textlength(trial, font=font, direction="rtl", language="fa")
        if width <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_strip(text: str, out: Path) -> tuple[int, list[str], float]:
    W, H = STRIP_W * SS, STRIP_H * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(str(FONT), FONT_SIZE * SS)
    lines = wrap_rtl(text, font, draw, MAX_W * SS)
    if len(lines) > 2:
        words = text.split()
        mid = len(words) // 2
        lines = [" ".join(words[:mid]), " ".join(words[mid:])]
    total_h = len(lines) * LINE_H * SS
    y = (H - total_h) / 2
    max_line_w = 0.0
    for line in lines:
        lw = draw.textlength(line, font=font, direction="rtl", language="fa") / SS
        max_line_w = max(max_line_w, lw)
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
    return len(lines), lines, max_line_w


def srt_ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def mmss(seconds: float) -> str:
    s = int(round(seconds))
    return f"{s // 60}:{s % 60:02d}"


def write_narration(v: dict, total: float) -> str:
    narr = {sid: text for sid, text in v["narration_en"]}
    scene_ids = [sc["id"] for sc in v["scenes"]]
    missing = [sid for sid in scene_ids if sid not in narr]
    extra = [sid for sid in narr if sid not in scene_ids]
    if missing or extra:
        raise ValueError(f"{v['key']} narration_en: missing={missing} extra={extra}")
    vid = v["key"].replace("video", "")
    head = (
        f"# English narration script — Video {vid}: {v['title_en']}\n\n"
        f"- **Video:** {vid}\n"
        f"- **Title:** {v['title_en']}\n"
        f"- **Language:** English (not used in final silent clip)\n"
        f"- **Total duration:** {mmss(total)} ({total:.0f} s)\n\n"
        "Timings follow the final scene timeline.\n\n"
    )
    parts = [head]
    for i, sc in enumerate(v["scenes"], start=1):
        title = v["title_en"] if sc["id"] == "title" else sc["slide"][0]
        dur = sc["end"] - sc["start"]
        parts.append(
            f"## Scene {i} — `{sc['id']}` — {title}\n\n"
            f"**Approx. time:** {mmss(sc['start'])}–{mmss(sc['end'])} ({sc['start']}–{sc['end']} s, {dur} s)\n\n"
            f"{narr[sc['id']].strip()}\n\n"
        )
    return "".join(parts)


def write_metadata(v: dict, total: float) -> str:
    chapters = []
    for i, sc in enumerate(v["scenes"], start=1):
        title = sc["slide"][0] if sc["id"] != "title" else v["title_en"]
        chapters.append(f"- `{mmss(sc['start'])}` {title}")
    tags = ", ".join(v["tags"])
    objectives = "\n".join(f"{i}. {o}" for i, o in enumerate(v["objectives"], start=1))
    return f"""# Publication metadata — {v['title_en']}

## Video
- File: `{v['filename']}.mp4`
- Duration: {total:.0f} s ({mmss(total)})
- Format: 1920x1080, 30 fps, H.264; no audio
- On-screen language: English; subtitles: Persian

## Title
{v['title_en']}

## Description
{v['description_en']}

## Keywords / tags
{tags}

## Learning objectives
{objectives}

## Chapters
{chr(10).join(chapters)}

## Source attribution and licence
{v['attribution']}

## Links
- Course page: {v['course_url']}
- Notebook: {v['source_url']}
- Repository: https://github.com/fum-cs/mfds
"""


def main() -> None:
    summary = {}
    clip_report = []
    for v in VIDEOS:
        key = v["key"]
        total = v["scenes"][-1]["end"]
        cues = []
        srt = []
        md = [f"# {v['title_en']} ({v['filename']})\n\n"]
        n = 0
        for sc in v["scenes"]:
            md.append(f"## Scene `{sc['id']}` ({sc['start']}–{sc['end']} s)\n\n")
            md.append("**Slide text**\n\n")
            for line in sc["slide"]:
                md.append(f"- {line}\n")
            md.append("\n**Persian subtitles**\n\n")
            for (a, b, text) in sc.get("cues_fa", []):
                n += 1
                if not (sc["start"] <= a < b <= sc["end"]):
                    raise ValueError(f"{key} {sc['id']}: cue {n} outside scene bounds ({a}-{b})")
                png = PUB_SUBS / key / f"cue_{n:02d}.png"
                nlines, lines, maxw = render_strip(text, png)
                if nlines > 2 or maxw > MAX_W:
                    raise ValueError(f"{key} cue {n}: layout overflow ({nlines} lines, {maxw:.0f}px): {text}")
                clip_report.append({"video": key, "cue": n, "lines": nlines, "max_width_px": round(maxw, 1), "duration": round(b - a, 1)})
                cues.append({"id": f"cue-{n:02d}", "scene": sc["id"], "from": round(a * FPS), "to": round(b * FPS), "start": a, "end": b, "file": f"subs/fa/{key}/cue_{n:02d}.png", "text": text})
                srt.append(f"{n}\n{srt_ts(a)} --> {srt_ts(b)}\n{text}\n")
                md.append(f"- `{a:05.1f}–{b:05.1f}` {text}\n")
            md.append("\n")
        scenes = []
        for sc in v["scenes"]:
            scenes.append({"id": sc["id"], "start": sc["start"], "end": sc["end"], "from": round(sc["start"] * FPS), "to": round(sc["end"] * FPS), "slide": sc["slide"]})
        props = {"key": key, "comp": v["comp"], "filename": v["filename"], "title_en": v["title_en"], "fps": FPS, "totalSeconds": total, "durationInFrames": round(total * FPS), "scenes": scenes, "cues": cues}
        (REM_DATA / f"{key}.json").write_text(json.dumps(props, ensure_ascii=False, indent=1), encoding="utf-8")
        (SUBS_OUT / f"{v['filename']}.fa.srt").write_text("\n".join(srt), encoding="utf-8")
        (CONTENT_OUT / f"{v['filename']}.md").write_text("".join(md), encoding="utf-8")

        en_script = write_narration(v, total)
        ddir = DELIV / v["filename"]
        ddir.mkdir(parents=True, exist_ok=True)
        (ddir / "narration-en.md").write_text(en_script, encoding="utf-8")
        (ddir / "subtitles.fa.srt").write_text("\n".join(srt), encoding="utf-8")
        (ddir / "metadata.md").write_text(write_metadata(v, total), encoding="utf-8")
        nslug = v["narration_slug"]
        (NARR_OUT / f"{nslug}.en.md").write_text(en_script, encoding="utf-8")

        summary[key] = {"total": total, "cues": n, "scenes": len(scenes)}
        print(f"{key}: {total}s, {len(scenes)} scenes, {n} cues")

    (ROOT / "validation" / "subtitle_layout.json").write_text(json.dumps(clip_report, ensure_ascii=False, indent=1), encoding="utf-8")
    two_line = sum(1 for r in clip_report if r["lines"] == 2)
    print(f"subtitle strips: {len(clip_report)} cues, {two_line} two-line, max width {max(r['max_width_px'] for r in clip_report):.0f}px")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

# build 0
