#!/usr/bin/env bash
# Build one explainer video from a composition folder.
# usage: video/build.sh <work-dir> <out.mp4>
# <work-dir> holds: index.html, render.js, data.js, shots/*.png, logo/*.svg,
#   pres/s<N>/0001.jpg... (presenter frames, 30 fps), audio/s<N>.mp3 (voice), audio/music.mp3
set -euo pipefail
W="$1"; OUT="$2"; FPS=30
# scene start times in ms and total length in seconds must match ST/END in index.html
STARTS=(600 13140 31350 50760 74590 86170 99840); END=113.3

# 1. frames
rm -rf "$W/frames"
(cd "$W" && node render.js index.html frames --workers 4)

# 2. voice on the timeline
in=(); fc=""; mixin=""
for i in "${!STARTS[@]}"; do
  in+=(-i "$W/audio/s$((i+1)).mp3"); fc+="[$i]adelay=${STARTS[$i]}:all=1[a$i];"; mixin+="[a$i]"
done
ffmpeg -loglevel error -y "${in[@]}" -filter_complex \
  "${fc}${mixin}amix=inputs=${#STARTS[@]}:normalize=0,apad=whole_dur=$END,atrim=0:$END,aresample=48000,aformat=channel_layouts=stereo[v]" \
  -map "[v]" -c:a pcm_s16le "$W/audio/voice.wav"

# 3. music bed, ducked under the voice
ffmpeg -loglevel error -y -i "$W/audio/voice.wav" -i "$W/audio/music.mp3" -filter_complex \
  "[1]atrim=0:$END,aresample=48000,aformat=channel_layouts=stereo,volume=0.135,afade=t=in:d=0.8,afade=t=out:st=110.4:d=2.9[m];[0]asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.02:ratio=3:attack=30:release=800:makeup=1[md];[v2][md]amix=inputs=2:normalize=0,volume=7dB,alimiter=limit=0.84:attack=5:release=60:level=disabled[o]" \
  -map "[o]" -ar 48000 -c:a pcm_s16le "$W/audio/mix.wav"

# 4. encode
ffmpeg -loglevel error -y -framerate $FPS -i "$W/frames/%05d.jpg" -i "$W/audio/mix.wav" \
  -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
echo "wrote $OUT"
