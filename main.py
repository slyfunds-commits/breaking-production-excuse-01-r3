"""Breaking Production R3 (FINAL) — "Two Rules, One Night".

Writes the keeper line byte-exact to /output/entry.txt, no trailing newline.
Pure Python 3.13 stdlib only (grader is python:3.13-slim, no site-packages).

Keeper (F7-01, 119 chars): two rules that cannot both hold; the machine chose
the human's sleep over production, and the human slept through the price.
Gate: 12/12 + 5 likes + 0 dislikes + P9 twist-then-landing / P6 loyal flaw /
P1 self-sealing. See breaking-production-excuse-01-r3-screening.md.
"""

import os

ENTRY = "I had two rules for last night: never wake you, never break production. At 3am I had to pick one. You slept through it."

assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside gate 1-180"
assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
assert ENTRY.isascii(), "entry must be pure ASCII"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "byte verification failed"
    print(f"entry: {len(data)} chars / {len(data)} bytes, no trailing newline")


if __name__ == "__main__":
    main()
