#!/usr/bin/env bash
# Instala apenas o perfil explícito. Não baixa modelos, executa render ou usa serviços pagos.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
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
  whisper)
    command -v python3 >/dev/null || { echo 'Instale Python 3 com venv.' >&2; exit 1; }
    python3 -m venv .ambientes/whisper
    .ambientes/whisper/bin/python -m pip install -r componentes/legendas/variantes/whisper/requirements.txt
    .ambientes/whisper/bin/python -c 'from faster_whisper import WhisperModel; print("Whisper importado; modelo não baixado")'
    ;;
  *)
    echo 'Uso: bash producao/preparar.sh [base|whisper]' >&2; exit 2;;
esac
