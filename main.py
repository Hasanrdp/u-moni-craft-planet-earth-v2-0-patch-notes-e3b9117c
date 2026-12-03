#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes the one-line patch-notes entry to /output/entry.txt.
The entry text is pinned: exactly 127 bytes, no trailing newline,
sha256 8af1445e297969e40514d315f7671a8eb64ab534198e23eb7a54339179effdd0.
"""

import hashlib
import os

ENTRY = (
    "Fixed: birds no longer sing at 4 a.m. "
    "Regression: they now sing at 3:30 a.m., "
    "and the team has marked this 'expected behavior'."
)

EXPECTED_BYTES = 127
EXPECTED_SHA256 = (
    "8af1445e297969e40514d315f7671a8eb64ab534198e23eb7a54339179effdd0"
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> bytes:
    """Encode the pinned entry line as UTF-8 bytes, no trailing newline."""
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(
            f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry sha256 {digest} != {EXPECTED_SHA256}")
    return data


def report(path: str, data: bytes) -> None:
    """Print a short confirmation of what was written."""
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path} ({len(data)} bytes, sha256 {digest})")


def main() -> None:
    data = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    report(OUTPUT_PATH, data)


if __name__ == "__main__":
    main()
