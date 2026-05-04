#!/usr/bin/env python3
"""Build a 1080p MP4 from the Keynote deck + per-slide MP3s.

Pipeline:
  1. Have Keynote export working-with-claude.pptx to PDF.
  2. Render each PDF page to PNG via PyMuPDF.
  3. ffmpeg-mux each PNG with its MP3, padding the audio by pauseSeconds[N].
  4. Concat all chunks to working-with-claude.mp4.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz  # pymupdf

ROOT = Path(__file__).parent
PPTX = ROOT / "working-with-claude.pptx"
AUDIO_DIR = ROOT / "working-with-claude-audio"
MANIFEST = AUDIO_DIR / "slides.json"
OUTPUT = ROOT / "working-with-claude.mp4"
WIDTH, HEIGHT = 1920, 1080
FPS = 30


def export_keynote_to_pdf(pptx: Path, pdf_out: Path) -> None:
    script = f'''
    tell application "Keynote"
        activate
        set theDoc to open POSIX file "{pptx}"
        delay 3
        export theDoc as PDF to POSIX file "{pdf_out}"
        close theDoc saving no
    end tell
    '''
    subprocess.run(["osascript", "-e", script], check=True)


def render_pdf_pages(pdf_path: Path, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)
    paths = []
    for i, page in enumerate(doc, start=1):
        # Compute zoom so the rendered page width hits WIDTH.
        page_w_pt = page.rect.width
        zoom = WIDTH / page_w_pt
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        out_path = out_dir / f"slide-{i:02d}.png"
        pix.save(out_path)
        paths.append(out_path)
    doc.close()
    return paths


def build_chunk(image: Path, audio: Path, pause_s: float, out: Path) -> None:
    vf = (
        f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,"
        f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1"
    )
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-loop", "1", "-i", str(image),
        "-i", str(audio),
        "-af", f"apad=pad_dur={pause_s}",
        "-vf", vf,
        "-r", str(FPS),
        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-shortest",
        str(out),
    ]
    subprocess.run(cmd, check=True)


def concat_chunks(chunks: list[Path], out: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        for c in chunks:
            f.write(f"file '{c}'\n")
        list_path = f.name
    try:
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", list_path,
            "-c", "copy", str(out),
        ]
        subprocess.run(cmd, check=True)
    finally:
        Path(list_path).unlink(missing_ok=True)


def main():
    if not PPTX.exists():
        sys.exit(f"missing {PPTX}")
    if not MANIFEST.exists():
        sys.exit(f"missing manifest {MANIFEST}; run generate_narration.py with --write-manifest first")
    slides = json.loads(MANIFEST.read_text())

    work = ROOT / ".video-work"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()

    pdf_path = work / "deck.pdf"
    print(f"[1/4] keynote → pdf: {pdf_path.name}", flush=True)
    export_keynote_to_pdf(PPTX, pdf_path)

    print(f"[2/4] pdf → png ({WIDTH}px wide)", flush=True)
    pngs = render_pdf_pages(pdf_path, work / "frames")
    if len(pngs) != len(slides):
        sys.exit(f"slide count mismatch: pdf has {len(pngs)} pages, manifest has {len(slides)}")

    chunks = []
    print(f"[3/4] building {len(slides)} chunks", flush=True)
    for slide in slides:
        n = slide["slide"]
        png = pngs[n - 1]
        mp3 = AUDIO_DIR / f"slide-{n:02d}.mp3"
        chunk = work / f"chunk-{n:02d}.mp4"
        print(f"      slide {n:>2} (pause {slide['pause_s']}s)", flush=True)
        build_chunk(png, mp3, slide["pause_s"], chunk)
        chunks.append(chunk)

    print(f"[4/4] concat → {OUTPUT.name}", flush=True)
    concat_chunks(chunks, OUTPUT)
    print(f"done: {OUTPUT}")


if __name__ == "__main__":
    main()
