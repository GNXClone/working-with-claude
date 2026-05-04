# Working With Claude — one month in

A 13-slide narrated preview talk: what it's like to work as an engineer when you no longer write code yourself.

**Watch:** https://gnxclone.github.io/working-with-claude/

## What's in here

- `working-with-claude.mp4` — the rendered video (1080p, ~8:30, ~14 MB).
- `narration-script.md` — the source script the narration was generated from.
- `working-with-claude-audio/` — per-slide MP3s + manifest.
- `index.html` — the GitHub Pages player.

## How it was built (no code touched)

1. **`generate_narration.py`** — parses `narration-script.md`, splits on `## SLIDE N` headers, applies the pronunciation map, calls the ElevenLabs API per slide, writes `slide-NN.mp3`.
2. **`run-presentation.applescript`** — drives Keynote in presentation mode: plays each MP3 (blocking via `afplay`), waits the per-slide `[PAUSE]` value, advances. For live presenting.
3. **`build_video.py`** — has Keynote export the deck to PDF, renders each page to a 1920px PNG via PyMuPDF, ffmpeg-muxes each PNG with its MP3 + silence padding, concatenates the chunks. For the embedded video.

The whole thing — script-to-video pipeline plus this site — was built in one Claude Code session. Took ~30 minutes.

## Reproducing

```bash
python3 -m venv .venv
.venv/bin/pip install elevenlabs pymupdf
# put your key in keychain:
security add-generic-password -U -a $(id -un) -s ELEVENLABS_API_KEY -A -w 'sk-...'
# generate audio:
.venv/bin/python generate_narration.py --voice-id CwhRBWXzGAHq8TQ4Fs17 --write-manifest
# build video:
.venv/bin/python build_video.py
```

You'll need `ffmpeg` (`brew install ffmpeg`) and Keynote.
