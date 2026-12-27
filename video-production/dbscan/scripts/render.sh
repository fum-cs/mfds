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

cd "$HERE"
"$PY" scripts/prepare_data.py
"$PY" scripts/build_subs.py

TARGETS=("$@")
if [ ${#TARGETS[@]} -eq 0 ]; then TARGETS=(video1); fi

mkdir -p "$EXPORTS"
cd "$OM/remotion-composer"

for key in "${TARGETS[@]}"; do
  comp="DbFundamentals"; slug="01-dbscan-density-based-clustering-fa"
  raw="$(mktemp --suffix=.mp4)"
  echo "Rendering $comp -> $slug.mp4"
  npx remotion render "$ENTRY" "$comp" "$raw" \
    --public-dir="$PUB" --codec=h264 --crf=20 --concurrency=4
  "$FF" -y -loglevel error -i "$raw" -c:v copy -an "$EXPORTS/$slug.mp4"
  rm -f "$raw"
  echo "--- $EXPORTS/$slug.mp4"
  "$FP" -v error -show_entries stream=codec_type,width,height,r_frame_rate \
        -show_entries format=duration,size -of default=nw=1 "$EXPORTS/$slug.mp4"
done

cd "$HERE"
"$PY" scripts/build_thumbnails.py
