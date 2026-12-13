"""Transcribe local media to reviewable word timestamps and SRT captions."""
import argparse
import json
from pathlib import Path


def stamp(seconds):
    milliseconds = max(0, round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3600000)
    minutes, milliseconds = divmod(milliseconds, 60000)
    seconds, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, help="New output directory")
    parser.add_argument("--language", help="Optional language code, e.g. hi or en")
    parser.add_argument("--model", default="base", help="Model name or local model directory")
    parser.add_argument("--cache-dir", help="Optional model cache directory")
    parser.add_argument("--allow-download", action="store_true",
                        help="Allow fetching a named model if needed")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error("Input media does not exist")
    if args.output.exists() or args.output.is_symlink():
        parser.error("Choose a new output directory")

    try:
        from faster_whisper import WhisperModel
        from faster_whisper.utils import download_model
    except ImportError as exc:
        parser.error(f"Install faster-whisper and its dependencies in the active environment: {exc}")

    model_dir = Path(args.model).expanduser()
    if not model_dir.is_dir():
        try:
            model_dir = Path(download_model(
                args.model, cache_dir=args.cache_dir,
                local_files_only=not args.allow_download,
            ))
        except (OSError, ValueError) as exc:
            parser.error(f"Check the model name, local directory or cache: {exc}")
    if not (model_dir / "tokenizer.json").is_file():
        parser.error("Use a complete model directory containing tokenizer.json")

    model = WhisperModel(str(model_dir), device="cpu", compute_type="int8",
                         local_files_only=True)
    segments, info = model.transcribe(str(args.input), language=args.language,
                                      word_timestamps=True, vad_filter=True)
    rows = []
    for seg in segments:
        rows.append({
            "start": seg.start, "end": seg.end, "text": seg.text.strip(),
            "words": [
                {"start": w.start, "end": w.end, "word": w.word, "probability": w.probability}
                for w in seg.words or []
            ],
        })
    result = {
        "source": args.input.name, "model": Path(args.model).name,
        "language": info.language, "language_probability": info.language_probability,
        "note": "ASR estimates. Review wording and timing against source audio.",
        "segments": rows,
    }
    cues = [
        f"{i}\n{stamp(s['start'])} --> {stamp(s['end'])}\n{s['text']}"
        for i, s in enumerate((s for s in rows if s["text"]), 1)
    ]
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / "transcript.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (args.output / "captions.srt").write_text(
        "\n\n".join(cues) + ("\n" if cues else ""), encoding="utf-8")
    print(json.dumps({"segments": len(rows), "language": info.language,
                      "output": str(args.output)}))


if __name__ == "__main__":
    main()
