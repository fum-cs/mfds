#!/usr/bin/env bash
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OM="/home/m.amintoosi@SAD.UM.AC.IR/Documents/OpenMontage"
PY="$OM/.venv/bin/python"
FF="$OM/.local/bin/ffmpeg"
FP="$OM/.local/bin/ffprobe"
ENTRY="$HERE/remotion/index.tsx"
PUB="$HERE/public"
EXPORTS="$HERE/exports"
AUDIO="$HERE/audio/narration.wav"

cd "$HERE"
"$PY" scripts/prepare_data.py
"$PY" scripts/build_subs.py

mkdir -p "$EXPORTS"
cd "$OM/remotion-composer"

comp="SpFundamentals"
silent_slug="01-spectral-clustering-silent"
raw="$(mktemp --suffix=.mp4)"
echo "Rendering $comp -> $silent_slug.mp4 (silent)"
npx remotion render "$ENTRY" "$comp" "$raw" \
  --public-dir="$PUB" --codec=h264 --crf=20 --concurrency=4
"$FF" -y -loglevel error -i "$raw" -c:v copy -an "$EXPORTS/$silent_slug.mp4"
rm -f "$raw"
echo "--- $EXPORTS/$silent_slug.mp4"
"$FP" -v error -show_entries stream=codec_type,width,height,r_frame_rate \
      -show_entries format=duration,size -of default=nw=1 "$EXPORTS/$silent_slug.mp4"

# Narrated version: mux the narration audio into an identical visual timeline.
if [ -f "$AUDIO" ]; then
  narrated_slug="01-spectral-clustering-fa"
  echo "Muxing narration -> $narrated_slug.mp4"
  "$FF" -y -loglevel error -i "$EXPORTS/$silent_slug.mp4" -i "$AUDIO" \
    -c:v copy -c:a aac -b:a 128k -shortest "$EXPORTS/$narrated_slug.mp4"
  echo "--- $EXPORTS/$narrated_slug.mp4"
  "$FP" -v error -show_entries stream=codec_type,width,height,r_frame_rate \
        -show_entries format=duration,size -of default=nw=1 "$EXPORTS/$narrated_slug.mp4"
fi

cd "$HERE"
"$PY" scripts/build_thumbnails.py