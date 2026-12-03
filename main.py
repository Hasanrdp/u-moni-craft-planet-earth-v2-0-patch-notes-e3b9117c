#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes one patch-note line to /output/entry.txt. The line is fixed and
deterministic: a changelog entry in which a fix for the dawn chorus
regresses into an earlier one, and the team shrugs it off as expected
behavior. The program checks the text against its pinned byte count and
SHA-256 before writing, so a changed line fails loudly instead of shipping
a different entry.
"""

import hashlib
import os
import sys

LINE = (
    "Fixed: birds no longer sing at 4 a.m. "
    "Regression: they now sing at 3:30 a.m., "
    "and the team has marked this 'expected behavior'."
)

EXPECTED_BYTES = 127
EXPECTED_SHA256 = "8af1445e297969e40514d315f7671a8eb64ab534198e23eb7a54339179effdd0"


def main() -> int:
    text = LINE
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            f"refusing to write: {len(data)} bytes, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"refusing to write: sha256 {digest}, expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1
    if not (1 <= len(text) <= 180) or not text.strip():
        print("refusing to write: line fails the 1-180 character gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
