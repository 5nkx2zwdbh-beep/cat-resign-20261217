#!/usr/bin/env python3
"""Cat resignation letter, one line at most 25 words. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'Dear human, I resign effective immediately: the 6 a.m. yowling was overtime, the litter box was never in my contract.'


def main():
    assert len(TEXT.split()) <= 25 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
