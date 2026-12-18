#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo 'Instale FFmpeg no PATH.' >&2; exit 1; }
envdir="${MUSICA_ENV:-$HOME/.venvs/transcricao-musical-0.1.0}"
if [ ! -x "$envdir/bin/python" ]; then
  if command -v python3.11 >/dev/null; then python3.11 -m venv "$envdir"
  else uv venv --seed --python 3.11 "$envdir"; fi
fi
py="$envdir/bin/python"
"$py" -c 'import sys; assert sys.version_info[:2]==(3,11)'
"$py" -m pip install setuptools==80.10.2 wheel==0.48.0
"$py" -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.5.1+cpu torchaudio==2.5.1+cpu
"$py" -m pip install -r requirements.txt
"$py" -m pip install --no-build-isolation crepe==0.0.16
"$py" -m pip check
"$py" testar.py
"$py" -c 'from demucs.pretrained import get_model; get_model("htdemucs")'
echo "Pronto. Python instalado em $py"
