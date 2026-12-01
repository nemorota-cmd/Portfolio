#!/usr/bin/env bash
# Compress a folder of images/videos for the website.
# The results go in media/uploads/ — push with GitHub Desktop, then pick them in /admin
# ("Choose an image / file") for your project.
#
# Usage:   ./tools/prepare-media.sh "/path/to/my/project folder" project-key [full-film.mov]
# Example: ./tools/prepare-media.sh ~/Downloads/Salomon salomon
#          ./tools/prepare-media.sh ~/Downloads/DN8 nike-dn8 290725_DN8_FULL_4x5.mov
#
# - images (jpg/png/tif/webp/heic)  -> media/uploads/<key>-NN.webp   (max 1800px)
# - videos (mov/mp4/m4v)            -> media/uploads/<key>-vNN-loop.mp4 (silent loop, 1080px)
#                                      + a poster image for each
# - the optional 3rd argument is a video in that folder to use as the full film
#   (with sound + controls), shown first.
# Needs ffmpeg:  brew install ffmpeg
set -euo pipefail
SRC="${1:?source folder}"; KEY="${2:?project key, e.g. salomon}"; FULL="${3:-}"
cd "$(dirname "$0")/.."
OUT="media/uploads"; mkdir -p "$OUT"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing: brew install ffmpeg"; exit 1; }

gallery=(); thumbs=(); cover=""
i=0; v=0
shopt -s nullglob nocaseglob

if [[ -n "$FULL" ]]; then
  f="$SRC/$FULL"
  ffmpeg -v error -y -i "$f" -vf "scale='min(1080,iw)':-2" -c:v libx264 -preset veryfast -crf 23 \
    -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$OUT/$KEY-full.mp4"
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  t=$(awk "BEGIN{print $dur*0.4}")
  ffmpeg -v error -y -ss "$t" -i "$f" -frames:v 1 -vf "scale='min(1080,iw)':-2" -q:v 80 "$OUT/$KEY-full-poster.webp"
  gallery+=("[\"F\",\"$KEY/$KEY-full.mp4\",\"$KEY/$KEY-full-poster.webp\"]")
  thumbs+=("\"$KEY/$KEY-full-poster.webp\""); cover="$KEY/$KEY-full-poster.webp"
fi

for f in "$SRC"/*.{mov,mp4,m4v}; do
  [[ -n "$FULL" && "$(basename "$f")" == "$FULL" ]] && continue
  v=$((v+1)); n=$(printf %02d $v)
  ffmpeg -v error -y -i "$f" -an -vf "scale='min(1080,iw)':-2" -c:v libx264 -preset veryfast -crf 26 \
    -pix_fmt yuv420p -movflags +faststart "$OUT/$KEY-v$n-loop.mp4"
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  t=$(awk "BEGIN{print $dur*0.4}")
  ffmpeg -v error -y -ss "$t" -i "$f" -frames:v 1 -vf "scale='min(1080,iw)':-2" -q:v 80 "$OUT/$KEY-v$n-poster.webp"
  gallery+=("[\"v\",\"$KEY/$KEY-v$n-loop.mp4\",\"$KEY/$KEY-v$n-poster.webp\"]")
  thumbs+=("\"$KEY/$KEY-v$n-poster.webp\""); [[ -z "$cover" ]] && cover="$KEY/$KEY-v$n-poster.webp"
  echo "video $f -> $OUT/$KEY-v$n-loop.mp4"
done

for f in "$SRC"/*.{jpg,jpeg,png,tif,tiff,webp,heic}; do
  i=$((i+1)); n=$(printf %02d $i)
  ffmpeg -v error -y -i "$f" -vf "scale='min(1800,iw)':'min(1800,ih)':force_original_aspect_ratio=decrease" \
    -q:v 82 "$OUT/$KEY-$n.webp"
  gallery+=("[\"i\",\"$KEY/$KEY-$n.webp\"]")
  thumbs+=("\"$KEY/$KEY-$n.webp\""); [[ -z "$cover" ]] && cover="$KEY/$KEY-$n.webp"
  echo "image $f -> $OUT/$KEY-$n.webp"
done

echo
echo "Done. ${#gallery[@]} files written to $OUT/ (cover suggestion: $cover)"
echo "Next: GitHub Desktop -> Commit -> Push, then in /admin add them to the project's Media."
