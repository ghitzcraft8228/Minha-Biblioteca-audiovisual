#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
perfil=${1:-codex}
case "$perfil" in
  base|codex|remotion|whisper) ;;
  *) echo 'Uso: bash producao/verificar.sh [base|codex|remotion|whisper]' >&2; exit 2 ;;
esac

export XDG_CACHE_HOME="${XDG_CACHE_HOME:-$ROOT/.ambientes/cache}"
export PLAYWRIGHT_BROWSERS_PATH="${PLAYWRIGHT_BROWSERS_PATH:-$ROOT/.ambientes/playwright}"
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1
export CHROMIUM_PATH="${CHROMIUM_PATH:-$(command -v chromium || command -v google-chrome || true)}"

if [[ "$perfil" == base || "$perfil" == codex ]]; then
  bash producao/preparar.sh base
  npm test
  npm run producao -- validar exemplos/producao
  npm run producao -- planejar exemplos/producao
  ffmpeg -hide_banner -encoders 2>/dev/null | awk '/ libx264 / {h=1} / aac / {a=1} END {exit !(h && a)}'
  ffmpeg -v error -f lavfi -i anullsrc=r=48000:cl=stereo -t 0.05 -c:a pcm_s16le -f wav - |
    ffprobe -v error -show_entries stream=codec_name,sample_rate,channels -of csv=p=0 - |
    awk '$0=="pcm_s16le,48000,2" {ok=1} END {exit !ok}'
  echo 'FFmpeg/FFprobe: WAV silencioso em memória e presença dos encoders H.264/AAC OK'
fi

case "$perfil" in
  codex)
    producao/visual/node_modules/.bin/hyperframes --version
    producao/visual/node_modules/.bin/hyperframes lint producao/visual/diagnostico
    node producao/visual/verificar.mjs
    npm --prefix exemplos/leitura-violao test
    .ambientes/audio/bin/python producao/verificar-audio.py
    ;;
  remotion)
    (cd producao/remotion && node_modules/.bin/remotion versions)
    node producao/visual/verificar.mjs --remotion
    ;;
  whisper)
    .ambientes/whisper/bin/python -c 'import av; from faster_whisper import WhisperModel; print("PyAV e Faster Whisper: imports OK")'
    node --test tests/whisper.test.js
    ;;
esac
