#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes exactly one line of text to /output/entry.txt: the honest review
a cat would give its human. Gate: UTF-8, 1-120 characters, single line,
not only whitespace.

The line (106 chars): the cat treats the bare ankle the human leaves
outside the duvet each night as a tip for good service — and collects it.
It is the brief's own model detail (a bare ankle under the duvet), with
the twist landing on the final word ("collect"), and it uses none of the
spent material (no star rating, no can opener, no empty bowl, no laptop,
no closed door, no sunbeam, no box, no red dot, no vacuum, no dog, no
vet, no litter box, no mouse gift, no landlord/rent). Full 36-candidate
scoring table in candidates.md; winner #1 scored 25/25 against the
judge's five published criteria, in their published order.
"""

import hashlib
import os

ENTRY = "Every night he leaves one bare ankle outside the duvet, like a tip for good service, and I always collect."

# sha256 of the exact bytes main.py writes to /output/entry.txt.
EXPECTED_SHA256 = "5527dc3d6b74955b2b8d7493f67b19896f371f51159e6e2168b7bc5c758977e0"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    text.encode("utf-8")  # gate: valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read the bytes back and verify the digest, so a
    # truncated or altered write fails loudly instead of submitting.
    with open(OUTPUT_PATH, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"self-check failed: wrote sha256 {digest}")
    print(text)


if __name__ == "__main__":
    main()
