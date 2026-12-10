#!/usr/bin/env python3
"""Materialize the pre-rendered Polish glyph atlas for the GameCube build.

The font's rasterized pixels are kept compressed in the repository so the
normal compiler does not need Pillow or a copy of the source font.
"""
import gzip
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSET = ROOT / "buildtools/ui/assets/ui_font_polish.inc.gz"
OUTPUT = ROOT / "cube/swiss/source/gui/ui_font_polish.inc"
EXPECTED_SHA256 = "00103aca8681f92195c9ff79020980ccedc9e8353d605d5439a56f077aa9d6d6"


def main() -> None:
    try:
        data = gzip.decompress(ASSET.read_bytes())
    except (OSError, EOFError) as error:
        raise SystemExit(f"Cannot decompress {ASSET}: {error}") from error

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"Polish font atlas checksum mismatch: {digest}; expected {EXPECTED_SHA256}"
        )

    if not OUTPUT.exists() or OUTPUT.read_bytes() != data:
        OUTPUT.write_bytes(data)
        print(f"Prepared {OUTPUT.relative_to(ROOT)} ({len(data)} bytes)")
    else:
        print(f"Polish font atlas is up to date: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
