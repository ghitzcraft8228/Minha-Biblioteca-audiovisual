#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root="${ROSVOT_HOME:-$HOME/.local/share/rosvot-0.1.0}"
mkdir -p "$root"
root="$(cd "$root" && pwd)"
rev=3c8332bf43adae35f6e4d64971862f2f6139b310
py="$root/venv/bin/python"
if [ ! -x "$py" ]; then
  if command -v python3.11 >/dev/null; then python3.11 -m venv "$root/venv"
  else uv venv --seed --python 3.11 "$root/venv"; fi
fi
command -v ffmpeg >/dev/null
"$py" -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.5.1+cpu torchaudio==2.5.1+cpu
"$py" -m pip install numpy==1.26.4 setuptools==80.10.2 pyworld==0.3.5 librosa==0.11.0 pretty-midi==0.2.11.post0 matplotlib tqdm pyyaml music21==10.5.2 einops scipy==1.17.1
"$py" -m pip check
cd "$root"
fetch() {
  if ! echo "$2  $1" | sha256sum -c - 2>/dev/null; then
    curl -fSL --retry 2 "$3" -o "$1.tmp"
    echo "$2  $1.tmp" | sha256sum -c -
    mv "$1.tmp" "$1"
  fi
}
fetch codigo.zip d29043100d58375392bce163e2de26749cec718ab6ab65c9efc3efd65959f0a0 "https://codeload.github.com/RickyL-2000/ROSVOT/zip/$rev"
fetch pesos.zip b6055e81315b93415c9bd7fc48e10a28a3da1bea960cab7385483bd7443ba852 'https://drive.usercontent.google.com/download?id=1JNtNT37KiLq9uFQqHk7JFs-3trxd3bRh&export=download&confirm=t'
unzip -qo codigo.zip
cd "ROSVOT-$rev"
unzip -qo ../pesos.zip
sed -i 's/device = torch.device(f"cuda:{int(rank)}")/device = torch.device("cpu")/;s/batch = move_to_cuda(batch, int(rank))/batch = dict(batch)/' inference/rosvot.py
PYTHONPATH=. "$py" inference/rosvot.py --help >/dev/null
