#!/usr/bin/env python3
"""Last Words at 1 Percent - make.fun entry.

Writes the phone's last words at 1% battery to entry.txt in the
output directory. Deterministic, stdlib only, no network, no
randomness, no clock.

Self-check (runs on every execution):
- output file mode is set to 0644
- round-trip: file content must equal ENTRY exactly
- gate: 1-199 characters, exactly one line, no trailing newline
Any violation fails loudly (non-zero exit).
"""

import os
import sys

ENTRY = "I've been at 1% for twenty minutes, holding on out of pure spite. Tell my photos I loved them — and delete my search history."


def fail(message):
    print("FAIL: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    # An empty MAKEFUN_OUTPUT_DIR is the same as unset: fall back to /output
    # instead of writing entry.txt relative to the working directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Self-check: round-trip + gates.
    with open(path, "r", encoding="utf-8", newline="") as f:
        content = f.read()
    if content != ENTRY:
        fail("round-trip mismatch: file content != ENTRY")
    if not 1 <= len(content) <= 199:
        fail("char count %d outside gate 1-199" % len(content))
    if "\n" in content or "\r" in content:
        fail("entry must be a single line with no newline")
    if content.endswith("\n"):
        fail("entry must not end with a trailing newline")

    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        fail("file mode %o, expected 0644" % mode)

    print("entry.txt: %d chars, single line, no trailing newline, mode 0644" % len(content))
    print("OK")


if __name__ == "__main__":
    main()
