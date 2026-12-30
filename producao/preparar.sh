#!/usr/bin/env bash
# Instala apenas o perfil explícito. Não baixa modelos, executa render ou usa serviços pagos.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
export npm_config_cache="${npm_config_cache:-$ROOT/.ambientes/npm-cache}"
export UV_CACHE_DIR="${UV_CACHE_DIR:-$ROOT/.ambientes/uv-cache}"
export XDG_CACHE_HOME="${XDG_CACHE_HOME:-$ROOT/.ambientes/cache}"
export PLAYWRIGHT_BROWSERS_PATH="${PLAYWRIGHT_BROWSERS_PATH:-$ROOT/.ambientes/playwright}"
export DO_NOT_TRACK=1
export HYPERFRAMES_NO_TELEMETRY=1

instalar_node() {
  npm ci --prefix "$1" --engine-strict --no-audit --no-fund
}

instalar_python() {
  local perfil=$1
  uv venv --python 3.12 --no-python-downloads --allow-existing ".ambientes/$perfil"
  uv pip sync --python ".ambientes/$perfil/bin/python" --require-hashes "producao/$perfil.txt"
}

case "${1:-base}" in
  base)
    if ! command -v node >/dev/null; then
      echo 'Instale Node.js 20+ antes de continuar.' >&2
      exit 1
    fi
    node -e 'if (+process.versions.node.split(".")[0] < 20) process.exit(1)' || {
      echo 'Node.js 20+ necessário.' >&2; exit 1;
    }
    node producao/cli.js doctor
    ;;
  visual)
    instalar_node producao/visual
    instalar_node exemplos/leitura-violao
    if [[ -n "${CHROMIUM_PATH:-}" ]]; then
      test -x "$CHROMIUM_PATH"
    elif ! command -v chromium >/dev/null && ! command -v google-chrome >/dev/null; then
      producao/visual/node_modules/.bin/playwright install chromium
    fi
    ;;
  remotion)
    ONNXRUNTIME_NODE_INSTALL=skip instalar_node producao/remotion
    ;;
  audio)
    instalar_python audio
    ;;
  fontes)
    instalar_python audio
    .ambientes/audio/bin/python producao/fontes.py
    ;;
  whisper)
    instalar_python whisper
    .ambientes/whisper/bin/python -c 'from faster_whisper import WhisperModel; print("Whisper importado; modelo não baixado")'
    ;;
  codex)
    bash producao/preparar.sh base
    bash producao/preparar.sh visual
    bash producao/preparar.sh fontes
    ;;
  *)
    echo 'Uso: bash producao/preparar.sh [base|codex|visual|remotion|audio|fontes|whisper]' >&2
    exit 2
    ;;
esac
