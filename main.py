#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Brief: a single line, at most 25 words, in which a house cat
formally resigns from its job of living with its human - feeding,
litter duty and 6 a.m. yowling as the terms of employment.
Hand-written 2026-12-17; word count verified locally (20).
"""
import os
from pathlib import Path

TEXT = (
    "Dear human, I resign effective immediately: the 6 a.m. "
    "yowling was overtime, the litter box was never in my contract."
)


def main():
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # the cat has left the building


if __name__ == "__main__":
    main()
