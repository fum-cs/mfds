#!/usr/bin/env python3
import json, os, re, sys
from pathlib import Path
import numpy as np
import wave
from piper import PiperVoice

HERE = Path(__file__).resolve().parents[1]
PROJ = HERE
sys.path.insert(0, str(PROJ / "scripts"))
from content_data import VIDEO

MODEL = Path(os.environ.get(
    "PIPER_MODEL",
    "/home/m.amintoosi@SAD.UM.AC.IR/.piper/models/en_US-lessac-medium.onnx",
))
OUT_ROOT = PROJ / "audio" / "scenes"
OUT_ROOT.mkdir(parents=True, exist_ok=True)

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def pack_sentences(text, limit=400):
    pieces, cur = [], ""
    for s in SENTENCE_SPLIT.split(text.strip()):
        if cur and len(cur) + 1 + len(s) > limit:
            pieces.append(cur); cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur:
        pieces.append(cur)
    return pieces


def main():
    voice = PiperVoice.load(str(MODEL))
    sr = None
    narr = {sid: t for sid, t in VIDEO["narration_en"]}
    durations = {}
    for idx, sc in enumerate(VIDEO["scenes"], 1):
        sid = sc["id"]
        text = narr.get(sid, "").strip()
        out_path = OUT_ROOT / f"scene_{idx:02d}_{sid}.wav"
        if not text:
            # Silent scene (e.g. a section title card): write an empty WAV.
            if sr is None:
                sr = 22050
            with wave.open(str(out_path), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(sr)
                w.writeframes(b"")
            durations[sid] = 0.0
            print(f"\n=== scene {idx} {sid} (silent) ===")
            continue
        print(f"\n=== scene {idx} {sid} ({len(text)} chars) ===")
        pieces = pack_sentences(text, 400)
        out_parts = []
        for pi, piece in enumerate(pieces, 1):
            chunks = list(voice.synthesize(piece))
            if sr is None:
                sr = chunks[0].sample_rate
            audio = np.concatenate([
                np.frombuffer(c.audio_int16_bytes, dtype=np.int16).astype(np.float32) / 32768.0
                for c in chunks
            ])
            out_parts.append(audio)
            if pi < len(pieces):
                out_parts.append(np.zeros(int(0.25 * sr), dtype=np.float32))
            print(f"  piece {pi}/{len(pieces)} dur={len(audio)/sr:.2f}s")
        final = np.concatenate(out_parts) if out_parts else np.zeros(0, dtype=np.float32)
        with wave.open(str(out_path), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sr)
            w.writeframes((final * 32767).astype(np.int16).tobytes())
        d = len(final) / sr
        durations[sid] = round(d, 3)
        print(f"  scene audio: {d:.2f}s -> {out_path.name}")

    (PROJ / "audio" / "durations.json").write_text(
        json.dumps(durations, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("\nDURATIONS:", json.dumps(durations))
    print("total", round(sum(durations.values()), 2))


if __name__ == "__main__":
    main()

# build 0
