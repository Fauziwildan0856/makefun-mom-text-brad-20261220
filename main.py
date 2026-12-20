# SPDX-License-Identifier: MIT
"""Who Is Brad? — entry for make.fun's "Mom Just Learned to Text: The One-Liner".

Writes the one-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies the gate:
UTF-8, 1-120 characters, a single line, not whitespace-only, and
byte-identical to the intended entry. Exits nonzero on any failure.
"""

import os
import sys

ENTRY = (
    "I used the microphone it changed bring home bread to bring home Brad. "
    "Your father is asking who Brad is. Love, Mom"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    with open(out_path, "rb") as fh:
        raw = fh.read()
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("verification failed: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1

    problems = []
    if raw.startswith(b"\xef\xbb\xbf"):
        problems.append("entry.txt starts with a UTF-8 BOM")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in written):
        problems.append("entry contains control characters")
    if not 1 <= len(written) <= 120:
        problems.append(f"length {len(written)} outside 1-120 characters")
    if "\n" in written or "\r" in written:
        problems.append("entry is not a single line")
    if not written.strip():
        problems.append("entry is whitespace only")
    if written != ENTRY:
        problems.append("read-back does not match the intended entry")

    if problems:
        for problem in problems:
            print(f"verification failed: {problem}", file=sys.stderr)
        return 1

    print(f"entry.txt written and verified: {len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
