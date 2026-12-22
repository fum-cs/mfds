#!/usr/bin/env bash
# Rebuild the complete SOM v2 video series from source.
# Usage: bash scripts/render.sh            (all five videos)
#        bash scripts/render.sh video1     (one video)
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OM="$(cd "$HERE/../.." && pwd)"
PY="$OM/.venv/bin/python"
FF="$OM/.local/bin/ffmpeg"
FP="$OM/.local/bin/ffprobe"
ENTRY="$HERE/remotion/index.tsx"
PUB="$HERE/public"
EXPORTS="$HERE/exports"

cd "$HERE"

# 1. Data, equations, subtitles, timing (deterministic, from the course notebooks)
"$PY" scripts/prepare_data.py
"$PY" scripts/build_equations.py
"$PY" scripts/build_subs.py

# 2. Render each Remotion composition, then strip the silent audio track
declare -A COMPS=(
  [video1]="SomFundamentalsV|01-som-fundamentals-v-example"
  [video2]="SomPythonV|02-som-python-v-example"
  [video3]="SomMesh|03-som-2d-gaussian-mesh"
  [video4]="SomPythonMesh|04-som-python-2d-example"
  [video5]="SomColour|05-som-colour-organization"
)

TARGETS=("$@")
if [ ${#TARGETS[@]} -eq 0 ]; then TARGETS=(video1 video2 video3 video4 video5); fi

mkdir -p "$EXPORTS"
cd "$OM/remotion-composer"

for key in "${TARGETS[@]}"; do
  IFS='|' read -r comp slug <<< "${COMPS[$key]}"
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
