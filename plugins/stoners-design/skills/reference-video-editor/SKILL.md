---
name: reference-video-editor
description: Edit supplied raw footage into a finished video using a text brief, a reference video, or both. Use for pacing and reference matching, cutting, color grading, dialogue cleanup, captions and export with local Python and FFmpeg. Use Remotion for optional graphics and check Premiere connectivity before editing.
---

# Reference video editor

Read the workspace instructions and any project style guide. Use the companion `video-editing` skill if installed. The workflow below also works independently. Deliver the requested edit and export unless the user only wants planning or analysis.

## Check the available tools

- Use Python 3 and a working FFmpeg and ffprobe pair. Respect any project-specific executable paths. Otherwise locate the binaries on PATH and check the selected build's filters and encoders. For burned subtitles, verify the `subtitles` filter, libass and fonts for the target writing systems. Pass the verified executable path to the rendering tools, including `IMAGEIO_FFMPEG_EXE` for MoviePy.
- The optional transcription helper requires `faster-whisper`, a compatible CTranslate2 Whisper model and its tokenizer. Use an isolated Python environment. Model weights and binaries are separate from this skill.
- Use other tools only as needed. PySceneDetect with OpenCV can find likely cuts. MoviePy v2 or ffmpeg-python can help build the render. OpenTimelineIO with the FCP adapter can handle timeline interchange. Other options include color-matcher, pysubs2 and auto-editor. Run scene analysis and speech recognition in separate processes if OpenCV and PyAV conflict on macOS.
- When available, use `ffmpeg-essentials` for conversion, `captions-subtitles` for timing and styling, `audio-mixing` for levels, `platform-export` for deliverables and `video-qa` for final checks. Use `video-edit` only for an explicit template request. For `edit-premiere-project`, verify Premiere and its connector with a live scratch edit first. Preserve an independent local render path.

## Optional local transcription

Run the helper from the skill directory, replacing the example paths. The destination must be new.

```sh
python3 scripts/transcribe.py path/to/clip.mp4 path/to/work/take01
```

The helper runs on CPU with int8 precision. It looks for the multilingual `base` model in the existing model cache by default. Set `--model` to a complete local model directory or another supported model name. Set `--cache-dir` to use an alternate cache. Use `--allow-download` only when obtaining model files is authorized. Supply `--language` with a language code such as `hi` or `en` when known.

Review `transcript.json` for estimated segment and word times and `captions.srt` for draft segment cues. Check names, mixed-language speech and quiet words against the recording. Rebuild cue timing after cuts. Keep working transcripts and source identifiers private unless their delivery was requested.

## Workflow

1. Inventory supplied media and references. Probe duration, rotation, resolution, rational frame rate, audio streams and color tags. Preserve originals. Keep raw sources, references, audio, graphics, work files, editable projects, exports and QA separate. Use only the supplied or authorized material. Retain source timing and relink information when making proxies.
2. Analyze the whole reference using scene boundaries, timestamped contact sheets, short playable excerpts and audio. Record pacing, framing, transitions, typography, color and sound. Separate observations from interpretation. Stills alone cannot establish pacing. Without a reference, derive the style from the brief.
3. Review dialogue, select takes and record source paths, in and out points, tracks and timeline positions in an edit decision list. Preserve meaning and sync. Keep speech at natural speed unless requested. Check every automatic silence cut. Avoid invented B-roll, unrequested punch-ins and background replacement.
4. Build a reproducible Python and FFmpeg project by default. Use integer frame or audio-sample timing and a deliberate output frame rate. For editable handoff, export OTIO or FCP7 XML as appropriate. Explain any effects, captions or retiming that may be lost during interchange. Label XML accurately and reserve the Premiere project designation for native project files.
5. Establish source gamma and gamut before technical transforms. Correct white balance and exposure, match shots, then build the creative look. Never relabel HDR as SDR. Blend any reference color transfer conservatively, checking skin tones, highlights and stability over time. Compare rendered frames before and after grading.
6. Clean dialogue lightly, preserve natural sound, duck approved music and measure loudness and true peak against delivery requirements. Check caption timing, readability and glyph coverage. Use Remotion for custom motion where helpful and retain editable sources.
7. Inspect a representative rendered preview, fix issues and continue to the full export within existing approval requirements. Preserve source geometry unless the brief requires cropping. Save meaningful versions and the exact render command or script.
8. Probe and fully decode the final export. Review motion, edits, captions, framing, start and end, color consistency and audio sync. Listen to speech and music when playback is available. Investigate detection flags before treating them as defects. Fix issues and recheck changed sections. Distinguish synthetic tool checks from actual media review.
9. Deliver the requested video format, defaulting to MP4, with reproducible source files, captions when applicable and a concise QA report. Identify unverified operations and limitations. Obtain authorization before sharing, publishing or sending anything externally.
