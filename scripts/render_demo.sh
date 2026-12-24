#!/usr/bin/env bash
set -euo pipefail
# Render a 1080x1920 demo reel with ffmpeg only (no downloads)
OUT="${1:-demo/demo-reel.mp4}"
ffmpeg -y -f lavfi -i "color=c=0x111111:s=1080x1920:d=6:r=30" -f lavfi -i "sine=frequency=220:d=6" -vf "drawtext=text='50 APPLICATIONS. 0 REPLIES.':fontcolor=white:fontsize=72:x=(w-text_w)/2:y=700,drawtext=text='Growthy Content OS':fontcolor=0xFF6A00:fontsize=56:x=(w-text_w)/2:y=900" -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest "$OUT"
echo "rendered $OUT"
