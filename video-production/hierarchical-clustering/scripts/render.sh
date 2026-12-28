#!/usr/bin/env bash
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OM="${OPENMONTAGE_HOME:-/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage}"
PY="${PYTHON:-$OM/.venv/bin/python}"
FF="${FFMPEG:-$OM/.local/bin/ffmpeg}"
FP="${FFPROBE:-$OM/.local/bin/ffprobe}"
ENTRY="$HERE/remotion/index.tsx"
PUB="$HERE/public"
EXPORTS="$HERE/exports"
AUDIO="$HERE/audio/narration.wav"

cd "$HERE"
"$PY" scripts/prepare_data.py
"$PY" scripts/build_subs.py

mkdir -p "$EXPORTS"
cd "$OM/remotion-composer"

comp="HcFundamentals"
silent_slug="01-hierarchical-clustering-silent"
raw="$(mktemp --suffix=.mp4)"
echo "Rendering $comp -> $silent_slug.mp4 (silent)"
npx remotion render "$ENTRY" "$comp" "$raw" \
  --public-dir="$PUB" --codec=h264 --crf=20 --concurrency=4
"$FF" -y -loglevel error -i "$raw" -c:v copy -an "$EXPORTS/$silent_slug.mp4"
rm -f "$raw"
echo "--- $EXPORTS/$silent_slug.mp4"
"$FP" -v error -show_entries stream=codec_type,width,height,r_frame_rate \
      -show_entries format=duration,size -of default=nw=1 "$EXPORTS/$silent_slug.mp4"

if [ -f "$AUDIO" ]; then
  narrated_slug="01-hierarchical-clustering-en"
  echo "Muxing narration -> $narrated_slug.mp4"
  "$FF" -y -loglevel error -i "$EXPORTS/$silent_slug.mp4" -i "$AUDIO" \
    -c:v copy -c:a aac -b:a 128k -shortest "$EXPORTS/$narrated_slug.mp4"
  echo "--- $EXPORTS/$narrated_slug.mp4"
  "$FP" -v error -show_entries stream=codec_type,width,height,r_frame_rate \
        -show_entries format=duration,size -of default=nw=1 "$EXPORTS/$narrated_slug.mp4"
fi

cd "$HERE"
"$PY" scripts/build_thumbnails.py 2>/dev/null || true