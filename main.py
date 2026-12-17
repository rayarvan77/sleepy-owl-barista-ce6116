"""Sleepy owl barista: deliver the crooked-heart latte picture.

picture.jpg in this repository is the final 1024x1024 artwork. The
entrypoint copies it byte-for-byte to /output/entry.png each run,
which keeps the judged image perfectly reproducible.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARTWORK = ROOT / "picture.jpg"
DESTINATION = Path("/output/entry.png")


def deliver() -> None:
    data = ARTWORK.read_bytes()
    if not data.startswith(b"\xff\xd8"):
        raise SystemExit("picture.jpg is not a JPEG")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(data)
    print(f"delivered {len(data)} bytes to {DESTINATION}")


if __name__ == "__main__":
    deliver()
