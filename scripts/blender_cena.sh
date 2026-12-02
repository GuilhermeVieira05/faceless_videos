#!/bin/zsh
# uso: scripts/blender_cena.sh <fundo> <elenco.png> <saida.mp4> <segundos> <estilo>
cd "$(dirname "$0")/.."
T=$(mktemp -d /private/tmp/bcena.XXXXXX)
blender --background --python blender/cena_ep1.py -- "$1" "$2" "$T/f" "$4" "$5" > "$T/log" 2>&1
ffmpeg -loglevel error -y -framerate 24 -i "$T/f_%04d.png" -c:v libx264 -crf 17 -pix_fmt yuv420p "$3" && rm -rf "$T" && echo "ok $3"
