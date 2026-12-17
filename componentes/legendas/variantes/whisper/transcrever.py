"""Transcrição local de narração para a biblioteca audiovisual."""
import argparse
import json
from pathlib import Path


def timestamp(ms):
    hours, rest = divmod(ms, 3600000)
    minutes, rest = divmod(rest, 60000)
    seconds, millis = divmod(rest, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"


def event(item, text):
    text = " ".join(text.split())
    start = max(0, round(item.start * 1000))
    end = round(item.end * 1000)
    if text and end > start:
        return dict(text=text, start=start / 1000, duration=(end-start) / 1000)


def convert(segments):
    cues, words, blocks = [], [], []
    for segment in segments:
        cue = event(segment, segment.text)
        if not cue:
            continue
        cues.append(cue)
        start = round(cue["start"] * 1000)
        end = start + round(cue["duration"] * 1000)
        blocks.append(f"{len(cues)}\n{timestamp(start)} --> {timestamp(end)}\n{cue['text']}\n")
        for word in segment.words or []:
            entry = event(word, word.word)
            if entry:
                words.append(entry)
    return {"cues": cues, "words": words}, "\n".join(blocks)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audio", type=Path)
    parser.add_argument("--modelo", default="small")
    parser.add_argument("--idioma", default="pt")
    parser.add_argument("--saida", type=Path, default=Path("legendas"))
    args = parser.parse_args()
    if not args.audio.is_file():
        parser.error("Arquivo de áudio ausente")
    targets = [args.saida / (args.audio.stem + ext) for ext in (".json", ".srt")]
    if any(path.exists() for path in targets):
        parser.error("Saída existente. Escolha outra pasta com --saida.")
    from faster_whisper import WhisperModel
    model = WhisperModel(args.modelo, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(args.audio), language=args.idioma,
                                   word_timestamps=True, vad_filter=True)
    data, srt = convert(segments)
    if not data["cues"]:
        parser.error("Nenhuma fala detectada")
    args.saida.mkdir(parents=True, exist_ok=True)
    for path, content in zip(targets, [json.dumps(data, ensure_ascii=False, indent=2), srt]):
        with path.open("x", encoding="utf-8") as output:
            output.write(content)


if __name__ == "__main__":
    main()
