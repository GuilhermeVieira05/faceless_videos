#!/bin/zsh
# Renderiza os clipes Blender 2.5D do ep.2 a partir das camadas geradas no Gemini (public/media/catolicismo/ep2-camadas)
cd /Users/guilhermevieira/Documents/Programacao/faceless_videos
L=public/media/catolicismo/ep2-camadas; O=public/media/catolicismo/ep2-blender
for n in 00 01 02 03 04 05 06 07 08 09 10; do [[ -s $L/$n-cast.png ]] && python3 scripts/recorta_elenco.py $L/$n-cast.png $L/$n-cast-rc.png && ffmpeg -loglevel error -y -i $L/$n-cast-rc.png -vf "colorkey=0x00C800:0.32:0.12,despill=type=green:mix=0.4" $L/$n-cast-sf.png; done
dur(){ /opt/homebrew/bin/python3 - "$1" <<'PY'
import subprocess,sys,math
n=int(sys.argv[1])
r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'public/audio/joana-darc-003-EC/scene-{n}.mp3'],capture_output=True,text=True)
print(math.ceil(float(r.stdout.strip())+1.5))
PY
}
i=0
for n in 00 01 02 03 04 05 06 07 08 09 10; do
  [[ -s $O/$n.mp4 ]] || scripts/blender_cena.sh $L/$n-bg.jpg $L/$n-cast-sf.png $O/$n.mp4 "$(dur $((10#$n)))" $((i%4))
  i=$((i+1))
done
echo BATCH_FIM
