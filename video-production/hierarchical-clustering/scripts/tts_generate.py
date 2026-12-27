#!/usr/bin/env python3
import argparse, json, re, time, os, sys
from pathlib import Path
import numpy as np
import soundfile as sf
import torch

CB_PY = "/home/m.amintoosi@SAD.UM.AC.IR/persian-tts-pronunciation-benchmark/venvs/chatterbox-tts/bin/python"
# ensure chatterbox importable
sys.path.insert(0, "/home/m.amintoosi@SAD.UM.AC.IR/persian-tts-pronunciation-benchmark/venvs/chatterbox-tts/lib/python3.12/site-packages")

from chatterbox.mtl_tts import ChatterboxMultilingualTTS

SENTENCE_SPLIT = re.compile(r"(?<=[.!?؟])\s+")

def pack_sentences(text, limit=450):
    pieces, cur = [], ""
    for s in SENTENCE_SPLIT.split(text.strip()):
        if cur and len(cur) + 1 + len(s) > limit:
            pieces.append(cur); cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur: pieces.append(cur)
    return pieces

def main():
    proj = Path("/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage/hierarchical-clustering-videos/hc-v2")
    sys.path.insert(0, str(proj / "scripts"))
    from content_data import VIDEO
    ckpt = Path("/home/m.amintoosi@SAD.UM.AC.IR/persian-tts-pronunciation-benchmark/chatterbox-pocketv2-experiment/metadata/chatterbox-local")
    voice = Path("/home/m.amintoosi@SAD.UM.AC.IR/persian-tts-pronunciation-benchmark/chatterbox-pocketv2-experiment/source/pocket-v2/voice-prompt-5s.wav")
    out_root = proj / "audio" / "scenes"
    out_root.mkdir(parents=True, exist_ok=True)

    print("loading model...")
    model = ChatterboxMultilingualTTS.from_local(str(ckpt), "cuda")
    sr = int(model.sr)
    gap = torch.zeros(1, int(0.25 * sr), dtype=torch.float32)

    narr = {sid: t for sid, t in VIDEO["narration_fa"]}
    durations = {}
    for idx, sc in enumerate(VIDEO["scenes"], 1):
        sid = sc["id"]
        text = narr[sid].strip()
        print(f"\n=== scene {idx} {sid} ({len(text)} chars) ===")
        pieces = pack_sentences(text, 450)
        out_parts = []
        for pi, piece in enumerate(pieces, 1):
            attempts=[]
            chosen=None
            for attempt in range(3):
                torch.manual_seed(0 + idx*100 + pi*10 + attempt)
                t1=time.time()
                wav = model.generate(piece, language_id="ar", audio_prompt_path=str(voice),
                    cfg_weight=0.5, exaggeration=0.5, temperature=0.8,
                    repetition_penalty=2.0, min_p=0.05, top_p=1.0)
                wav = wav.detach().cpu().float()
                dur = wav.shape[-1]/sr
                short = dur < len(piece)/40.0
                attempts.append((attempt+1, round(dur,3), bool(short)))
                if (not short) or attempt==2:
                    chosen=wav; break
            out_parts.append(chosen)
            if pi < len(pieces):
                out_parts.append(gap)
            print(f"  piece {pi}/{len(pieces)} dur={chosen.shape[-1]/sr:.2f}s short_takes={[a for a in attempts]}")
        final = torch.cat(out_parts, dim=-1)
        out_path = out_root / f"scene_{idx:02d}_{sid}.wav"
        sf.write(str(out_path), final.squeeze(0).numpy(), sr, subtype="FLOAT")
        d = final.shape[-1]/sr
        durations[sid] = round(d, 3)
        print(f"  scene audio: {d:.2f}s -> {out_path.name}")

    (proj/"audio"/"durations.json").write_text(json.dumps(durations, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nDURATIONS:", json.dumps(durations))
    print("total", round(sum(durations.values()),2))

if __name__=="__main__":
    main()
