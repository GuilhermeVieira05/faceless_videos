#!/bin/zsh
# Renderiza os clipes Blender 2.5D do ep.1 (aguarda as imagens do Gemini)
cd /Users/guilhermevieira/Documents/Programacao/faceless_videos
L=public/media/catolicismo/ep1-camadas; O=public/media/catolicismo/ep1-blender; C=public/media/catolicismo/camadas
true
for n in 01 02 03 04 05 07 08 09; do ffmpeg -loglevel error -y -i $L/$n-cast.png -vf "colorkey=0x00C800:0.32:0.12,despill=type=green:mix=0.4" $L/$n-cast-sf.png; done
dur(){ /opt/homebrew/bin/python3 - "$1" <<'PY'
import subprocess,sys,math
n=int(sys.argv[1]); best=0
for ident in ('EB','EC'):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'public/audio/joana-darc-002-{ident}/scene-{n}.mp3'],capture_output=True,text=True)
    best=max(best,float(r.stdout.strip()))
print(math.ceil(best+1.5))
PY
}
render(){ scripts/blender_cena.sh "$2" "$3" "$O/$1.mp4" "$(dur $4)" "$5"; }
#CAST=4.2 render 00 $C/fundo-orleans.jpg $C/joana-sem-fundo.png 0 0
render 01 $L/01-bg.jpg $L/01-cast-sf.png 1 1
render 02 $L/02-bg.jpg $L/02-cast-sf.png 2 3
render 03 $L/03-bg.jpg $L/03-cast-sf.png 3 0
render 04 $L/04-bg.jpg $L/04-cast-sf.png 4 1
render 05 $L/05-bg.jpg $L/05-cast-sf.png 5 2
#CAST=4.2 render 06 $C/fundo-orleans.jpg $C/joana-sem-fundo.png 6 3
render 07 $L/07-bg.jpg $L/07-cast-sf.png 7 0
render 08 $L/08-bg.jpg $L/08-cast-sf.png 8 1
render 09 $L/09-bg.jpg $L/09-cast-sf.png 9 2
echo BATCH_FIM
