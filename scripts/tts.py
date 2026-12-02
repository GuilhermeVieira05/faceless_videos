#!/usr/bin/env python3
"""
Gera a narração (um mp3 por cena) de um roteiro JSON usando o edge-tts.

  pip install edge-tts
  python3 scripts/tts.py content/programacao/001-typescript-any.json
  python3 scripts/tts.py content/ingles/001-i-agree.json --voice pt-BR-FranciscaNeural --force

Os arquivos vão para public/audio/<id-do-roteiro>/scene-<n>.mp3. O Remotion detecta
esses arquivos sozinho e ajusta a duração de cada cena ao áudio.

Voz: "gemini:Fenrir" usa o Gemini-TTS (estilo em voz.json > estilo_gemini; rate vira atempo).
Cena pode ter "estilo": "Diga de forma calma e conclusiva: " (só Gemini).
Voz: "voice" na cena > "voice" no roteiro > --voice > pt-BR-AntonioNeural.
Para frases em inglês, ponha "voice": "en-US-AriaNeural" na cena.

Obs.: o edge-tts usa as vozes do Edge por uma biblioteca não oficial. Serve bem para testar;
se o canal crescer, vale trocar por uma voz paga/licenciada ou pela sua própria voz.
"""
import argparse
import asyncio
import json
import re
import sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    sys.exit("Instale a dependência primeiro:  pip install edge-tts")

HERE = Path(__file__).resolve().parent


def load_json(name: str) -> dict:
    f = HERE / name
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


CONFIG = load_json("voz.json")
DEFAULT_VOICE = CONFIG.get("voice", "pt-BR-AntonioNeural")
DEFAULT_RATE = CONFIG.get("rate", "+0%")
DEFAULT_PITCH = CONFIG.get("pitch", "+0Hz")
TRIM = bool(CONFIG.get("trim_silencio", False))  # corta o silêncio do começo e do fim de cada mp3
PRONUNCIA = {k: v for k, v in load_json("pronuncia.json").items() if not k.startswith("_")}


def aplicar_pronuncia(text: str) -> str:
    """Troca palavras só no texto falado, usando scripts/pronuncia.json."""
    for palavra, fala in PRONUNCIA.items():
        text = re.sub(rf"(?<![\w-]){re.escape(palavra)}(?![\w-])", fala, text, flags=re.IGNORECASE)
    return text


ESTILO_GEMINI = CONFIG.get("estilo_gemini",
    "Diga de forma rápida, tensa e empolgada, como um narrador de vídeo curto de tecnologia: ")


def gemini_key() -> str:
    import os
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"]
    for f in (Path.home() / ".config/watch/.env", HERE.parent / ".env"):
        if f.exists():
            for line in f.read_text().splitlines():
                if line.startswith("GEMINI_API_KEY="):
                    return line.split("=", 1)[1].strip().strip("\"'")
    sys.exit("Sem GEMINI_API_KEY (ambiente, ~/.config/watch/.env ou .env)")


def gemini_pcm(text: str, voice_name: str, estilo: str) -> bytes:
    import base64, time, urllib.request, urllib.error
    body = {"contents": [{"parts": [{"text": estilo + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}}}}
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent"
    for tentativa in range(4):
        req = urllib.request.Request(url, json.dumps(body).encode(),
                                     {"Content-Type": "application/json", "x-goog-api-key": gemini_key()})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=120))
            return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        except (urllib.error.HTTPError, KeyError, IndexError) as e:
            print(f"  gemini-tts falhou ({e}); tentativa {tentativa + 1}/4")
            time.sleep(4 * (tentativa + 1))
    sys.exit("Gemini-TTS falhou 4 vezes")


async def synth_gemini(text: str, voice_name: str, rate: str, out: Path, estilo: str) -> None:
    import subprocess
    pcm = await asyncio.to_thread(gemini_pcm, text, voice_name, estilo)
    tmp = out.with_suffix(".tmp.mp3")
    tempo = 1 + int(rate.replace("%", "").replace("+", "") or 0) / 100  # +18% -> 1.18
    af = f"atempo={tempo:.3f}," if abs(tempo - 1) > 0.01 else ""
    af += "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse," \
          "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-",
                    "-af", af, "-b:a", "128k", str(tmp)], input=pcm, check=True)
    tmp.rename(out)


async def synth(text: str, voice: str, rate: str, pitch: str, out: Path, estilo: str = "") -> None:
    if voice.startswith("gemini:"):
        await synth_gemini(text, voice.split(":", 1)[1], rate, out, estilo or ESTILO_GEMINI)
        return
    tmp = out.with_suffix(".tmp.mp3")
    await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(str(tmp))
    if TRIM:
        import shutil, subprocess
        if shutil.which("ffmpeg"):
            cut = out.with_suffix(".trim.mp3")
            silence = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06"
            r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-af",
                                f"{silence},areverse,{silence},areverse", str(cut)])
            if r.returncode == 0 and cut.exists():
                cut.replace(tmp)
    tmp.rename(out)  # só aparece com o nome final quando terminou de gravar


async def main() -> None:
    parser = argparse.ArgumentParser(description="Gera narração por cena com edge-tts")
    parser.add_argument("script", help="caminho do roteiro .json")
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--rate", default=DEFAULT_RATE, help='velocidade, ex.: "+10%%"')
    parser.add_argument("--pitch", default=DEFAULT_PITCH, help='tom, ex.: "+2Hz"')
    parser.add_argument("--force", action="store_true", help="regera mesmo se o mp3 já existir")
    args = parser.parse_args()

    script = json.loads(Path(args.script).read_text(encoding="utf-8"))
    out_dir = Path(__file__).resolve().parent.parent / "public" / "audio" / script["id"]
    out_dir.mkdir(parents=True, exist_ok=True)

    for i, scene in enumerate(script["scenes"]):
        text = scene.get("narration")
        if not text:
            continue
        out = out_dir / f"scene-{i}.mp3"
        voice = scene.get("voice") or script.get("voice") or args.voice
        spoken = aplicar_pronuncia(text)
        stamp = out.with_suffix(".txt")
        estilo = scene.get("estilo", "")
        signature = f"{voice}|{args.rate}|{args.pitch}|{estilo}|{spoken}" + ("|trim" if TRIM else "")
        unchanged = stamp.exists() and stamp.read_text(encoding="utf-8") == signature
        if out.exists() and unchanged and not args.force:
            print(f"cena {i + 1}: sem mudanças, pulando (use --force para regerar)")
            continue
        print(f"cena {i + 1}: {voice}")
        await synth(spoken, voice, args.rate, args.pitch, out, estilo)
        stamp.write_text(signature, encoding="utf-8")

    print(f"Pronto: {out_dir}")


if __name__ == "__main__":
    asyncio.run(main())
