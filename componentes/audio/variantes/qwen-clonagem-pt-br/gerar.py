"""Narração local com referência autorizada. Linux; falha se não puder bloquear a rede."""
import argparse
import ctypes
import errno
import os
import socket
from pathlib import Path


def bloquear_rede():
    for k, v in {
        "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
        "HF_HUB_DISABLE_TELEMETRY": "1", "DO_NOT_TRACK": "1",
        "GRADIO_ANALYTICS_ENABLED": "False", "OTEL_SDK_DISABLED": "true",
        "WANDB_DISABLED": "true", "ONNX_DISABLE_TELEMETRY": "1",
        "HF_HUB_DISABLE_XET": "1",
    }.items():
        os.environ[k] = v
    for k in list(os.environ):
        if k.lower().endswith("_proxy"):
            os.environ.pop(k, None)
    lib = ctypes.CDLL("libseccomp.so.2")
    lib.seccomp_init.argtypes = [ctypes.c_uint32]
    lib.seccomp_init.restype = ctypes.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    lib.seccomp_syscall_resolve_name.restype = ctypes.c_int
    lib.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    lib.seccomp_load.argtypes = [ctypes.c_void_p]
    lib.seccomp_release.argtypes = [ctypes.c_void_p]
    ctx = lib.seccomp_init(0x7fff0000)
    if not ctx:
        raise RuntimeError("Falha ao iniciar seccomp.")
    try:
        for nome in (b"socket", b"connect", b"sendto", b"sendmsg", b"sendmmsg"):
            nr = lib.seccomp_syscall_resolve_name(nome)
            if nr < 0 or lib.seccomp_rule_add(ctx, 0x00050000 | errno.EPERM, nr, 0):
                raise RuntimeError(f"Não foi possível bloquear {nome!r}.")
        if lib.seccomp_load(ctx):
            raise RuntimeError("Não foi possível bloquear operações de rede.")
    finally:
        lib.seccomp_release(ctx)
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM):
            raise RuntimeError("Bloqueio de rede não efetivado.")
    except PermissionError:
        print("OFFLINE: criação de socket bloqueada pelo kernel.", flush=True)


def fora_do_repositorio(p):
    p = p.expanduser().resolve()
    if any((diretorio / ".git").exists() for diretorio in (p.parent, *p.parents)):
        raise ValueError("Mantenha arquivos de voz, texto privado e saídas fora de repositórios Git.")
    return p


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check-offline", action="store_true")
    p.add_argument("--modelo", type=Path)
    p.add_argument("--referencia", type=Path)
    p.add_argument("--transcricao", type=Path)
    p.add_argument("--texto", type=Path, help="Arquivo UTF-8 com texto a sintetizar.")
    p.add_argument("--saida", type=Path)
    p.add_argument("--modo", choices=["icl", "xvector"], default="icl")
    p.add_argument("--threads", type=int, default=7)
    p.add_argument("--dtype", choices=["bfloat16", "float32"], default="bfloat16")
    p.add_argument("--max-tokens", type=int, default=300)
    args = p.parse_args()
    bloquear_rede()
    if args.check_offline:
        return
    if not all((args.modelo, args.referencia, args.texto, args.saida)):
        p.error("Informe --modelo, --referencia, --texto e --saida.")
    if args.modo == "icl" and not args.transcricao:
        p.error("Modo icl exige uma transcrição exata da referência.")
    modelo = args.modelo.expanduser().resolve()
    if not (modelo / "config.json").is_file():
        p.error("O modelo Base deve estar previamente baixado em um diretório local.")
    referencia = fora_do_repositorio(args.referencia)
    texto = fora_do_repositorio(args.texto).read_text(encoding="utf-8").strip()
    transcricao = (
        fora_do_repositorio(args.transcricao).read_text(encoding="utf-8").strip()
        if args.modo == "icl" else None
    )
    saida = fora_do_repositorio(args.saida)
    if saida.suffix.lower() != ".wav" or not texto:
        p.error("Use uma saída WAV e texto não vazio.")
    if saida.exists():
        p.error("A saída já existe; escolha outro nome para preservar o arquivo.")
    if args.modo == "icl" and not transcricao:
        p.error("A transcrição deve ser preenchida.")
    if args.threads < 1 or args.max_tokens < 1:
        p.error("threads e max-tokens devem ser positivos.")
    try:
        import onnxruntime
        onnxruntime.disable_telemetry_events()
    except ImportError:
        pass
    import torch
    import soundfile as sf
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(args.threads)
    model = Qwen3TTSModel.from_pretrained(
        str(modelo), device_map="cpu", dtype=getattr(torch, args.dtype),
        attn_implementation="sdpa", local_files_only=True,
    )
    cond = model.create_voice_clone_prompt(
        ref_audio=str(referencia), ref_text=transcricao,
        x_vector_only_mode=args.modo == "xvector",
    )
    wavs, sr = model.generate_voice_clone(
        text=texto, language="Portuguese", voice_clone_prompt=cond,
        max_new_tokens=args.max_tokens,
    )
    saida.parent.mkdir(parents=True, exist_ok=True)
    sf.write(saida, wavs[0], sr)
    print("WAV gerado. Confira sotaque, interpretação, pronúncia e final da fala antes do uso.")


if __name__ == "__main__":
    main()
