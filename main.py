#!/usr/bin/env python3
"""Satu emoji untuk pasar hari ini: rollercoaster.

Kemarin pasar crypto jatuh keras (BTC sempat ke $41.541, ketakutan ekstrem),
hari ini memantul naik lagi. Satu hari yang sama menampung dua arah yang
berlawanan: panik lalu lega, jatuh lalu bangkit. Emoji rollercoaster
menangkap itu semua dalam satu gambar — naik turun yang bikin mual, tapi
tetap ada yang naik lagi setelahnya.
"""

import os

ENTRY = "\U0001f3a2"
MAX_CHARS = 280


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    text.encode("utf-8")
    return text


def pick_output():
    for candidate in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(candidate), exist_ok=True)
            with open(candidate, "w", encoding="utf-8") as handle:
                handle.write("")
            return candidate
        except OSError:
            continue
    raise OSError("no writable output location")


def main():
    entry = validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    with open(path, encoding="utf-8") as handle:
        back = handle.read()
    if back != entry:
        raise ValueError("read-back does not match entry")
    # Juri membaca byte di disk, bukan string di memori: periksa ulang
    # byte mentahnya — tolak trailing newline dan validasi lagi terhadap
    # batas 280 karakter setelah decode.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry must not end with a trailing newline byte")
    decoded = raw.decode("utf-8")
    if decoded != entry:
        raise ValueError("decoded disk bytes do not match entry")
    if len(decoded) > MAX_CHARS:
        raise ValueError("decoded disk bytes exceed the 280-char gate")
    print(f"wrote {path} ({len(entry)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
