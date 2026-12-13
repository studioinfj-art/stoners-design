---
name: platform-export
description: Export a finished master video for YouTube, YouTube Shorts, X/Twitter, LinkedIn, Instagram, TikTok, or website embeds with correct codec, size, loudness and aspect ratio. Use when the user asks to prepare, optimize, compress, or publish a video for a specific platform.
---

# Platform Export

## Project defaults

For a brief with supplied footage, use the project instructions and the `reference-video-editor` workflow when available. Preserve the original media, natural speech and requested framing. Use the actual delivery frame rate, aspect ratio, color pipeline and audio targets. Treat all numeric settings below as examples. Choose a new output location and confirm the required FFmpeg filters and codecs are installed.

Render one high-quality master, then derive each platform file from it. Do not re-render the project per platform.

## Master settings

H.264 (`libx264`), `yuv420p`, project frame rate, CRF 16 to 18, AAC 192 to 256 kbps at 48 kHz, `-movflags +faststart`.

## Example layouts

Confirm current platform limits and account-specific restrictions before delivery. Use the layout approved for the project. Exporting a file does not grant permission to publish it.

| Placement | Example frame | Check |
| --- | --- | --- |
| Landscape video | 1920 × 1080 | Retain the approved crop and frame rate. |
| Shorts, Reels or TikTok | 1080 × 1920 | Check captions and faces against platform overlays. |
| Portrait feed | 1080 × 1350 | Recompose when a center crop would cut off the subject. |
| Square feed | 1080 × 1080 | Check titles and preview thumbnails. |
| Web embed | 1280 × 720 | Check actual browser playback and file size. |

## Recipes

```bash
# YouTube
ffmpeg -i master.mp4 -c:v libx264 -preset slow -crf 18 -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart out/youtube.mp4

# Vertical (Shorts, Reels, TikTok): fit with padding
ffmpeg -i master.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2" -c:v libx264 -crf 18 -c:a aac -b:a 192k -movflags +faststart out/vertical.mp4

# X / Twitter (cap width at 1280)
ffmpeg -i master.mp4 -vf "scale='min(1280,iw)':-2" -c:v libx264 -preset medium -crf 24 -profile:v main -c:a aac -b:a 128k -ar 44100 -movflags +faststart out/x.mp4

# LinkedIn
ffmpeg -i master.mp4 -vf "scale='min(1920,iw)':-2" -c:v libx264 -crf 22 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out/linkedin.mp4

# Web embed
ffmpeg -i master.mp4 -vf scale=1280:-2 -c:v libx264 -crf 26 -c:a aac -b:a 128k -movflags +faststart out/web.mp4
ffmpeg -i master.mp4 -vf scale=1280:-2 -c:v libvpx-vp9 -crf 32 -b:v 0 -c:a libopus -b:a 96k out/web.webm
```

## Loudness

Normalize speech content to about -14 LUFS integrated for this example, true peak -1.5 dB:

```bash
ffmpeg -i master.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k out/normalized.mp4
```

Follow the broadcaster’s delivery specification for broadcast. For best accuracy, run `loudnorm` twice (measure with `print_format=json`, then apply the measured values).

## Batch script

`scripts/export_platforms.py` in this skill folder exports several targets in one run. Use a fresh output directory. The script refuses to overwrite files. Install Python 3 and put FFmpeg on PATH. These presets assume a compatible SDR master.

```bash
python scripts/export_platforms.py master.mp4 --targets youtube,x,linkedin,web --out out/
python scripts/export_platforms.py master.mp4 --targets vertical --dry-run
```

## Checklist

- Output opens in a browser `<video>` tag (H.264, yuv420p, faststart).
- File size is under the target limit (check with `ffprobe` or `ls -lh`).
- Captions are burned in for muted platforms, or an SRT is delivered alongside.
- Export a separate thumbnail if requested.
