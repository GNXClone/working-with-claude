#!/usr/bin/env python3
"""Parse narration-script.md and generate per-slide MP3s via ElevenLabs."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_SCRIPT = Path(__file__).parent / "narration-script.md"
DEFAULT_OUTDIR = Path(__file__).parent / "working-with-claude-audio"
DEFAULT_MODEL = "eleven_multilingual_v2"

PRONUNCIATIONS = [
    (r"\bclaudedev-work\b", "claude-dev-work"),
    (r"\bclaude-mpitts\b", "claude M-Pitts"),
    (r"\bpgvector\b", "P-G vector"),
    (r"\bPittsBot\b", "Pitts-bot"),
    (r"\bV1\b", "vee-one"),
    (r"\bV2\b", "vee-two"),
    (r"\bJSON\b", "jay-son"),
]

SLIDE_HEADER_RE = re.compile(r"^##\s+SLIDE\s+(\d+)\b.*$", re.MULTILINE)
PAUSE_RE = re.compile(r"\[PAUSE:\s*([\d.]+)\s*s\]")


def read_keychain_secret(service: str, account: str = "mpitts") -> str:
    result = subprocess.run(
        ["security", "find-generic-password", "-a", account, "-s", service, "-w"],
        capture_output=True, text=True, check=True,
    )
    return result.stdout.strip()


def parse_script(path: Path) -> list[dict]:
    text = path.read_text()
    matches = list(SLIDE_HEADER_RE.finditer(text))
    slides = []
    for i, m in enumerate(matches):
        slide_num = int(m.group(1))
        body_start = m.end()
        body_end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[body_start:body_end]

        # Stop at the next top-level non-slide section if any leaked in.
        next_section = re.search(r"^##\s+(?!SLIDE)", body, re.MULTILINE)
        if next_section:
            body = body[: next_section.start()]

        pause_match = PAUSE_RE.search(body)
        pause_s = float(pause_match.group(1)) if pause_match else 1.0

        # Extract blockquoted dialogue lines.
        spoken_lines = []
        for line in body.splitlines():
            stripped = line.lstrip()
            if stripped.startswith(">"):
                content = stripped[1:].lstrip()
                if content:
                    spoken_lines.append(content)
        spoken = "\n".join(spoken_lines).strip()

        # Apply pronunciation substitutions.
        for pat, repl in PRONUNCIATIONS:
            spoken = re.sub(pat, repl, spoken)

        slides.append({"slide": slide_num, "text": spoken, "pause_s": pause_s})
    return slides


def generate_slide(client, voice_id: str, model_id: str, text: str, out_path: Path,
                   stability: float, similarity: float, style: float) -> None:
    audio = client.text_to_speech.convert(
        voice_id=voice_id,
        model_id=model_id,
        text=text,
        voice_settings={
            "stability": stability,
            "similarity_boost": similarity,
            "style": style,
            "use_speaker_boost": True,
        },
        output_format="mp3_44100_128",
    )
    with open(out_path, "wb") as f:
        for chunk in audio:
            if chunk:
                f.write(chunk)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--voice-id", required=True, help="ElevenLabs voice id")
    p.add_argument("--script", type=Path, default=DEFAULT_SCRIPT)
    p.add_argument("--outdir", type=Path, default=DEFAULT_OUTDIR)
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--slides", help="comma-separated slide numbers; default = all")
    p.add_argument("--suffix", default="", help="suffix appended before .mp3 (e.g. -voiceA)")
    p.add_argument("--stability", type=float, default=0.50)
    p.add_argument("--similarity", type=float, default=0.75)
    p.add_argument("--style", type=float, default=0.10)
    p.add_argument("--write-manifest", action="store_true",
                   help="write slides.json with text + pause_s for each slide")
    args = p.parse_args()

    args.outdir.mkdir(parents=True, exist_ok=True)

    slides = parse_script(args.script)
    if args.write_manifest:
        manifest_path = args.outdir / "slides.json"
        manifest_path.write_text(json.dumps(slides, indent=2))
        print(f"wrote {manifest_path}")

    target = set(int(s) for s in args.slides.split(",")) if args.slides else None

    api_key = read_keychain_secret("ELEVENLABS_API_KEY")
    from elevenlabs.client import ElevenLabs
    client = ElevenLabs(api_key=api_key)

    for slide in slides:
        n = slide["slide"]
        if target is not None and n not in target:
            continue
        out_path = args.outdir / f"slide-{n:02d}{args.suffix}.mp3"
        word_count = len(slide["text"].split())
        print(f"slide {n:>2} ({word_count:>3}w, pause {slide['pause_s']}s) -> {out_path.name}",
              flush=True)
        generate_slide(client, args.voice_id, args.model, slide["text"], out_path,
                       args.stability, args.similarity, args.style)


if __name__ == "__main__":
    main()
