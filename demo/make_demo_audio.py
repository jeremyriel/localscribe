#!/usr/bin/env python3
"""Build the synthetic demo recordings used in Local Scribe's documentation.

Every voice is macOS text-to-speech and every person, place and study in
demo/scripts/*.txt is fictional, so the recordings contain no real
participant data and can be shared freely.

Requirements: macOS (for `say`) and ffmpeg, either on PATH or available
through the `imageio-ffmpeg` Python package. Pillow is optional; without it,
the video's still frame is a plain colour.

    python3 demo/make_demo_audio.py            # writes demo/media/*
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE / "scripts"
MEDIA = HERE / "media"

# Output format per script: audio (.m4a) or a video with a still frame (.mp4).
OUTPUTS = {
    "01-garden-focus-group": "m4a",
    "02-garden-interview-video": "mp4",
    "03-entrevista-es": "m4a",
}
GAP_SAME = 0.45   # seconds of silence between lines by the same speaker
GAP_TURN = 2.2    # ... and between speaking turns (> 1.5 s, where the editor splits untagged turns)
ROOM_TONE = 0.006 # amplitude of pink-noise room tone; pure digital silence makes Whisper hallucinate
RATE = 182        # words per minute, close to conversational pace


def ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg not found: install it, or `pip install imageio-ffmpeg`.")


def parse(path: Path) -> tuple[str, list[tuple[str, str, str]]]:
    title, lines = path.stem, []
    for raw in path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        if raw.startswith("@title"):
            title = raw[len("@title"):].strip()
            continue
        speaker, voice, text = (part.strip() for part in raw.split("|", 2))
        lines.append((speaker, voice, text))
    return title, lines


def still_frame(title: str, out: Path) -> bool:
    try:
        from PIL import Image, ImageDraw, ImageFont  # type: ignore
    except ImportError:
        return False
    img = Image.new("RGB", (1280, 720), "#16252b")
    d = ImageDraw.Draw(img)
    try:
        big = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 46)
        small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 28)
    except OSError:
        big = small = ImageFont.load_default()
    d.text((80, 280), title, font=big, fill="#e8efe9")
    d.text((80, 360), "Synthetic demo recording · fictional people and places · text-to-speech voices",
           font=small, fill="#9fb4b0")
    d.text((80, 620), "Local Scribe documentation", font=small, fill="#4fd1c0")
    img.save(out)
    return True


def build(name: str, kind: str, ff: str, tmp: Path) -> Path:
    title, lines = parse(SCRIPTS / f"{name}.txt")
    parts: list[Path] = []
    prev = None
    for i, (speaker, voice, text) in enumerate(lines):
        aiff = tmp / f"{name}-{i:03d}.aiff"
        subprocess.run(["say", "-v", voice, "-r", str(RATE), "-o", str(aiff), text], check=True)
        if prev is not None:
            gap = tmp / f"{name}-{i:03d}-gap.aiff"
            secs = GAP_SAME if speaker == prev else GAP_TURN
            subprocess.run([ff, "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                            f"anullsrc=r=22050:cl=mono", "-t", str(secs), str(gap)], check=True)
            parts.append(gap)
        parts.append(aiff)
        prev = speaker

    listing = tmp / f"{name}.list"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    dry = tmp / f"{name}-dry.wav"
    subprocess.run([ff, "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-ar", "22050", "-ac", "1", str(dry)], check=True)
    # Mix in quiet room tone so the "silences" sound like a real room.
    wav = tmp / f"{name}.wav"
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(dry),
                    "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude={ROOM_TONE}:sample_rate=22050",
                    "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]",
                    "-map", "[a]", "-ac", "1", str(wav)], check=True)

    MEDIA.mkdir(exist_ok=True)
    out = MEDIA / f"{name}.{kind}"
    if kind == "m4a":
        subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(wav), "-c:a", "aac", "-b:a", "64k",
                        "-metadata", f"title={title}", str(out)], check=True)
    else:
        frame = tmp / f"{name}.png"
        if still_frame(title, frame):
            video_in = ["-loop", "1", "-framerate", "1", "-i", str(frame)]
        else:
            video_in = ["-f", "lavfi", "-i", "color=c=0x16252b:s=1280x720:r=1"]
        import wave
        with wave.open(str(wav)) as w:
            seconds = w.getnframes() / float(w.getframerate())
        subprocess.run([ff, "-loglevel", "error", "-y", *video_in, "-i", str(wav), "-t", f"{seconds:.2f}",
                        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "1",
                        "-c:a", "aac", "-b:a", "64k", "-shortest",
                        "-metadata", f"title={title}", str(out)], check=True)
    return out


def main() -> None:
    if sys.platform != "darwin":
        sys.exit("The demo recordings are voiced with macOS `say`; run this on a Mac.")
    ff = ffmpeg()
    with tempfile.TemporaryDirectory() as t:
        for name, kind in OUTPUTS.items():
            out = build(name, kind, ff, Path(t))
            print(f"wrote {out.relative_to(HERE.parent)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
