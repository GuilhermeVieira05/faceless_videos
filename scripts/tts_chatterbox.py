#!/usr/bin/env python3
"""
Narração por clone de voz local (Chatterbox Multilingual) — sem cota, sem custo.
Roda com o python do venv do Chatterbox (fora do repo):
  /private/tmp/chatterbox/.venv/bin/python scripts/tts_chatterbox.py content/programacao/008b-s3-queda-curto.json [--rate +5%] [--ref scripts/voz-ref/fenrir.wav] [--cenas 6,7]
Gera public/audio/<id>/scene-<n>.mp3. Cada cena é gerada até 4x e fica a mais plausível
(o modelo às vezes repete sílabas e alonga a fala: descarta quem passa de 1,6x a duração esperada).
Campos opcionais por cena: "exaggeration" (0.25-1.0, mais baixo = mais calmo) e "cfg_weight".
"""
import argparse, json, re, subprocess, sys, tempfile
from pathlib import Path
import torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

HERE = Path(__file__).resolve().parent
PRON = {k: v for k, v in json.loads((HERE / "pronuncia.json").read_text()).items() if not k.startswith("_")}

def falado(t):
    for k, v in PRON.items():
        t = re.sub(rf"(?<![\w-]){re.escape(k)}(?![\w-])", v, t, flags=re.I)
    return t

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("--rate", default="+5%")
ap.add_argument("--ref", default=str(HERE / "voz-ref" / "fenrir.wav"))
ap.add_argument("--cenas", default="")
a = ap.parse_args()
sc = json.loads(Path(a.script).read_text())
out = HERE.parent / "public" / "audio" / sc["id"]; out.mkdir(parents=True, exist_ok=True)
only = {int(x) for x in a.cenas.split(",") if x}
tempo = 1 + int(a.rate.replace("%", "").replace("+", "")) / 100
dev = "mps" if torch.backends.mps.is_available() else "cpu"
m = ChatterboxMultilingualTTS.from_pretrained(device=dev)
SIL = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06"
for i, s in enumerate(sc["scenes"]):
    txt = s.get("narration")
    if not txt or (only and i not in only): continue
    esperado = max(1.5, len(txt.split()) / 2.7)
    melhor = None
    for t in range(4):
        w = m.generate(falado(txt), language_id="pt", audio_prompt_path=a.ref,
                       exaggeration=s.get("exaggeration", 0.55), cfg_weight=s.get("cfg_weight", 0.4))
        d = w.shape[-1] / m.sr
        score = abs(d - esperado) + (5 if d > esperado * 1.6 else 0)
        print(f"cena {i} tentativa {t+1}: {d:.1f}s (esperado ~{esperado:.1f}s)", flush=True)
        if melhor is None or score < melhor[0]: melhor = (score, w, d)
        if d <= esperado * 1.3: break
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "x.wav"; ta.save(str(wav), melhor[1], m.sr)
        af = f"atempo={tempo:.3f},{SIL},areverse,{SIL},areverse"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af", af, "-b:a", "128k", str(out / f"scene-{i}.mp3")], check=True)
    (out / f"scene-{i}.txt").write_text(f"chatterbox|{a.rate}|{txt}", encoding="utf-8")
print("Pronto", out)
